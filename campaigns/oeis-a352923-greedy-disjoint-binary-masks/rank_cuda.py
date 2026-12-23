"""Exact fixed-point rank calculation on GPU with Python controls."""
import ctypes as C
import sys
from pathlib import Path
from time import perf_counter
from rank_certificate import L, upper_steps, check, run
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'oeis-a256174-boomerang-fractions'))
from band_cuda import Device,U,S

code=r"""
typedef unsigned long long Q;
extern "C" __global__ void caps(unsigned *out, unsigned lo, unsigned end) {
    unsigned n=lo+blockIdx.x*blockDim.x+threadIdx.x;
    if(n>=end) return;
    const Q scale=1ull<<30;
    unsigned t=1, k=1;
    Q a=(scale+n-1)/n,y=a;
    const Q bound=(n&1)?scale:scale/2;
    while(k<n/2 || y<bound) {
        unsigned u=k+1,v=n-k;
        if(y>scale || a>scale*(n+1) || k>n/2){out[n-lo]=0;return;}
        y+=((a+y)*u+v-1)/v;
        a=((a+scale)*u+v-1)/v;
        ++k;
        while(k<n/2 && y>scale) {
            u=k+1; v=n-k;
            if(a>scale*(n+1) || y>scale*(n+3)){out[n-lo]=0;return;}
            y=((y-scale)*u+v-1)/v;
            a=((a+scale)*u+v-1)/v;
            ++k;
        }
        ++t;
    }
    out[n-lo]=t;
}
"""

def main():
    t0=perf_counter()
    dev=Device()
    try:
        fn=dev.build(code,'caps')
        ptr=dev.alloc(4*2048)
        print('setup',perf_counter()-t0,flush=True)
        total=0
        for lo in range(2,L,2048):
            hi=min(lo+2048,L)
            t0=perf_counter()
            dev.call('cuMemsetD32_v2',ptr,U(0),S(2048))
            dev.launch(fn,(8,1,1),[ptr,U(lo),U(hi)])
            r=(U*2048)()
            dev.call('cuMemcpyDtoH_v2',C.byref(r),ptr,S(4*2048))
            dt=perf_counter()-t0
            total+=dt
            t0=perf_counter()
            for n in (range(lo,hi) if lo==2 else (lo,hi-1)):
                if r[n-lo]!=upper_steps(n):raise ValueError(n,r[n-lo])
            print('GPU sec',round(dt,5),'control sec',round(perf_counter()-t0,5),flush=True)
            run(lo,hi,lambda n:r[n-lo])
        print('total GPU with transfers',total)
    finally:
        dev.close()

if __name__=='__main__':main()
