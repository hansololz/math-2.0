"""Read the low-source successors written by wider.ps1. Compare NVRTC with Python."""
import ctypes as C
from pathlib import Path
from time import perf_counter
from array import array
from collections import Counter
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'oeis-a256174-boomerang-fractions'))
from band_cuda import Device, U, S, P

kernel = r"""
extern "C" __global__ void profile(unsigned *f, unsigned n, unsigned *out){
    unsigned x = blockIdx.x * blockDim.x + threadIdx.x;
    unsigned N = 1u << n;
    if(x >= N) return;
    unsigned M=N-1, d=M-x, y=f[x], q=y>>n;
    if(!y || (x&y) || q>=64){atomicAdd(out+256,1);return;}
    atomicAdd(out+q,1);
    atomicMax(out+64+q,(unsigned)__popc(d));
    if((y&M)==d) atomicAdd(out+128+q,1);
    if(x>=N/2 && q<(f[x-N/2]>>(n-1))) atomicAdd(out+192+q,1);
    // If this fails, d points to the first lift that lost a block.
    if(x>=N/2 && q<(f[x-N/2]>>(n-1))) atomicMax(out+257,d+1);
    if(d!=(y&M) && (f[M-(y&M)]>>n)<=q) atomicAdd(out+258,1);
    if(d==(y&M) && d) {
        for(unsigned j=d; j; j&=j-1){
            if((f[x|(j&-j)]>>n)<=q) atomicAdd(out+259,1);
        }
    }
}
"""
def cpu(f,n):
    N=1<<n
    o=[0]*260
    for x in range(N):
        d=N-1-x
        y=f[x]
        q,r=divmod(y,N)
        assert y and not x&y and q<64
        o[q]+=1
        o[q+64]=max(o[q+64],d.bit_count())
        o[q+128]+=int(d==r)
        if x>=N//2 and q<f[x-N//2]>>(n-1):
            o[q+192]+=1
            o[257]=max(o[257],d+1)
        if d!=r:
            assert f[N-1-r]>>n>q
        else:
            while d:
                assert f[x|(d&-d)]>>n>q
                d&=d-1
    return o

def main(nmax):
    path=here.parents[1]/'.local'/'a352923'/('low%d.bin'%nmax)
    assert path.stat().st_size==4<<nmax and sys.byteorder=='little'
    f=array('I')
    with path.open('rb') as h:f.fromfile(h,1<<nmax)
    assert f.itemsize==4
    t0=perf_counter()
    dev=Device()
    try:
        func=dev.build(kernel,'profile')
        g=dev.alloc(path.stat().st_size)
        res=dev.alloc(260*4)
        print('setup',round(perf_counter()-t0,4),flush=True)
        t0=perf_counter()
        dev.call('cuMemcpyHtoD_v2',g,P(f.buffer_info()[0]),S(path.stat().st_size))
        print('upload',round(perf_counter()-t0,4),flush=True)
        for n in range(1,nmax+1):
            t0=perf_counter()
            dev.call('cuMemsetD32_v2',res,U(0),S(260))
            dev.launch(func,(((1<<n)+255)//256,1,1),[g,U(n),res])
            output=(U*260)()
            dev.call('cuMemcpyDtoH_v2',C.byref(output),res,S(260*4))
            o=list(output)
            dt=perf_counter()-t0
            assert o[256]==o[258]==o[259]==0 and sum(o[0:64])==1<<n
            if n<=15 or n in (18,20):
                t0=perf_counter()
                control=cpu(f,n)
                assert o==control,(n,[(i,a,b) for i,(a,b) in enumerate(zip(o,control)) if a!=b])
                if n>=15: print('CPU exact profile match',n,round(perf_counter()-t0,4))
            p=f[(1<<n)-1]>>n
            B=[sum(o[q:64]) for q in range(p+1)]
            failed=[q for q in range(1,n+1,2) if q>p or B[q]<1<<(n-q)]
            print(n,'GPU',round(dt,5),'p',p,'lift failures',sum(o[192:256]),'max d',o[257]-1,'odd failures',failed,flush=True)
            if n>=15:
                print('B',*B)
                print('T',*o[128:129+p])
                print('rank',*[max(o[64+q:128]) for q in range(p+1)])
    finally:
        dev.close()
if __name__=='__main__':
    main(int(sys.argv[1]))
