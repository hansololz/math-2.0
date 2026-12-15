"""Small local CUDA driver wrapper for the integer band experiment on Windows.
Uses the installed NVRTC library. Only compile the bundled, reviewed source.
"""
import ctypes as C
import os
from pathlib import Path
import sys

I, U, Q, P, S = C.c_int, C.c_uint, C.c_uint64, C.c_void_p, C.c_size_t
B = C.byref


def check(code, name):
    if code:
        raise RuntimeError(f'{name} returned {code}')


class Device:
    def __init__(self):
        if sys.platform != 'win32':
            raise RuntimeError('Windows driver expected')
        kernel = C.WinDLL('kernel32.dll')
        mask, system = S(), S()
        check(not kernel.GetProcessAffinityMask(P(-1), B(mask), B(system)), 'affinity')
        if mask.value.bit_count()*10 > 3*system.value.bit_count():
            raise RuntimeError('Set CPU affinity first')
        home = Path(os.environ['LOCALAPPDATA'])/'Programs/Ollama/lib/ollama/cuda_v13'
        self.dlls = os.add_dll_directory(str(home))
        self.builtins = C.WinDLL(str(home/'nvrtc-builtins64_130.dll'))
        self.rtc = C.WinDLL(str(home/'nvrtc64_130_0.dll'))
        self.driver = C.WinDLL(str(Path(os.environ['WINDIR'])/'System32/nvcuda.dll'))
        self.call('cuInit', 0)
        dev = I()
        self.call('cuDeviceGet', B(dev), 0)
        name = C.create_string_buffer(256)
        self.call('cuDeviceGetName', name, 256, dev)
        major, minor = I(), I()
        self.call('cuDeviceGetAttribute', B(major), 75, dev)
        self.call('cuDeviceGetAttribute', B(minor), 76, dev)
        self.arch = f'compute_{major.value}{minor.value}'
        self.dev = dev
        self.ctx = P()
        self.call('cuDevicePrimaryCtxRetain', B(self.ctx), dev)
        self.call('cuCtxSetCurrent', self.ctx)
        self.ptrs = []
        self.modules = []
        print('CUDA', name.value.decode(), self.arch, 'CPU mask', mask.value, flush=True)

    def call(self, fn, *args):
        check(getattr(self.driver, fn)(*args), fn)

    def build(self, src, name):
        prog = P()
        rtc = self.rtc
        check(rtc.nvrtcCreateProgram(B(prog), src.encode('ascii'), b'band.cu',
                                     0, None, None), 'create')
        try:
            flags = (C.c_char_p*1)(('--gpu-architecture='+self.arch).encode())
            code = rtc.nvrtcCompileProgram(prog, 1, flags)
            length = S()
            check(rtc.nvrtcGetProgramLogSize(prog, B(length)), 'log length')
            log = C.create_string_buffer(length.value)
            check(rtc.nvrtcGetProgramLog(prog, log), 'get log')
            if log.value:
                print(log.value.decode())
            check(code, 'compile')
            check(rtc.nvrtcGetPTXSize(prog, B(length)), 'ptx length')
            ptx = C.create_string_buffer(length.value)
            check(rtc.nvrtcGetPTX(prog, ptx), 'get ptx')
        finally:
            check(rtc.nvrtcDestroyProgram(B(prog)), 'destroy')
        module, func = P(), P()
        self.call('cuModuleLoadData', B(module), ptx)
        self.modules.append(module)
        self.call('cuModuleGetFunction', B(func), module, name.encode())
        return func

    def alloc(self, size):
        p = Q()
        self.call('cuMemAlloc_v2', B(p), S(size))
        self.ptrs.append(p)
        return p

    def launch(self, func, grid, args):
        params = (P*len(args))(*(C.addressof(a) for a in args))
        self.call('cuLaunchKernel', func, *grid, 256, 1, 1, 0, None, params, None)
        self.call('cuCtxSynchronize')

    def close(self):
        for p in self.ptrs:
            self.call('cuMemFree_v2', p)
        for m in self.modules:
            self.call('cuModuleUnload', m)
        self.call('cuDevicePrimaryCtxRelease_v2', self.dev)
        self.dlls.close()
