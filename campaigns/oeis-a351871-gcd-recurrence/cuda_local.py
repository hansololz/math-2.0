"""Use the locally installed NVRTC compiler and CUDA driver, Windows x64.
No files written by this module. Only compile the supplied local kernel source.
"""
import os
from pathlib import Path
import ctypes as c

ptr=c.c_void_p
ref=c.byref
buf=c.create_string_buffer
U=c.c_uint64
I=c.c_int
location=Path(os.environ["LOCALAPPDATA"])/"Programs/Ollama/lib/ollama/cuda_v13"
directory=os.add_dll_directory(str(location))
builtins=c.WinDLL(str(location/"nvrtc-builtins64_130.dll"))
rtc=c.WinDLL(str(location/"nvrtc64_130_0.dll"))
driver=c.WinDLL("nvcuda.dll")
def check(code):
    if code: raise RuntimeError("CUDA status",code)

def init():
    check(driver.cuInit(0))
    device=I()
    check(driver.cuDeviceGet(ref(device),0))
    name=buf(128)
    check(driver.cuDeviceGetName(name,len(name),device))
    ctx=ptr()
    check(driver.cuDevicePrimaryCtxRetain(ref(ctx),device))
    check(driver.cuCtxSetCurrent(ctx))
    print("CUDA",name.value.decode(),flush=True)
    return ctx

class Kernel:
    def __init__(self,source,entry):
        prog=ptr()
        check(rtc.nvrtcCreateProgram(ref(prog),source.encode('ascii'),b'kernel.cu',0,None,None))
        options=(c.c_char_p*2)(b'--gpu-architecture=sm_120',b'--std=c++17')
        code=rtc.nvrtcCompileProgram(prog,len(options),options)
        n=U()
        check(rtc.nvrtcGetProgramLogSize(prog,ref(n)))
        log=buf(n.value)
        check(rtc.nvrtcGetProgramLog(prog,log))
        if log.value: print(log.value.decode(errors="replace"))
        check(code)
        check(rtc.nvrtcGetCUBINSize(prog,ref(n)))
        binary=buf(n.value)
        check(rtc.nvrtcGetCUBIN(prog,binary))
        check(rtc.nvrtcDestroyProgram(ref(prog)))
        self.module,self.function=ptr(),ptr()
        check(driver.cuModuleLoadData(ref(self.module),binary))
        check(driver.cuModuleGetFunction(ref(self.function),self.module,entry.encode('ascii')))
    def run(self,blocks,threads,*args):
        typed=[U(x) for x in args]
        params=(ptr*len(args))(*(c.addressof(v) for v in typed))
        check(driver.cuLaunchKernel(self.function,blocks,1,1,threads,1,1,0,None,params,None))
        check(driver.cuCtxSynchronize())

class Buffer:
    def __init__(self,words):
        self.data=(U*words)()
        addr=U()
        check(driver.cuMemAlloc_v2(ref(addr),U(c.sizeof(self.data))))
        self.address=addr.value
    def send(self):
        check(driver.cuMemcpyHtoD_v2(U(self.address),self.data,U(c.sizeof(self.data))))
    def read(self):
        check(driver.cuMemcpyDtoH_v2(self.data,U(self.address),U(c.sizeof(self.data))))
        return list(self.data)
