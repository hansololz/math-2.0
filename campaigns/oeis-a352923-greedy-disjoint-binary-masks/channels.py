"""Estimate omitted high blocks from the returns to the low interval. Exact counts."""
from pathlib import Path
import ctypes as C
from time import perf_counter
from array import array
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'oeis-a256174-boomerang-fractions'))
from band_cuda import U,P,S,Device

kernel=r"""
extern "C" __global__ void channels(unsigned *f, unsigned n, unsigned width, unsigned *out){
    unsigned t=blockIdx.x*blockDim.x+threadIdx.x;
    unsigned N=1u<<n;
    unsigned q=t>>n, d=t&(N-1);
    if(q>=width)return;
    unsigned a=f[t],b=f[N-1-d]>>n;
    if(a<N){
        atomicAdd(out+q,1);
        if(q>=b){
            atomicAdd(out+64+q,1);
            atomicMax(out+128+q,d+1);
        }
        if((a+d)==N-1)atomicAdd(out+192+q,1);
        if(a+d>N-1) atomicAdd(out+256,1);
    } else if(q<b)atomicAdd(out+257,1);
}
"""

def cpu(f,n,w):
    N=1<<n
    o=[0]*258
    for t in range(N*w):
        q,d=divmod(t,N)
        if f[t]<N:
            o[q]+=1
            if q>=f[N-1-d]//N:
                o[64+q]+=1
                o[128+q]=d+1
            if f[t]+d==N-1:o[192+q]+=1
        elif q<f[N-1-d]//N:raise ArithmeticError
    return o

def main():
    from escapes import data
    f=data(27)
    dev=Device()
    try:
        fn=dev.build(kernel,'channels')
        ptr=dev.alloc(4<<27)
        dst=dev.alloc(4*258)
        dev.call('cuMemcpyHtoD_v2',ptr,P(f.buffer_info()[0]),S(4<<27))
        for n in range(1,26):
            w=min(64,1<<(27-n))
            t0=perf_counter()
            dev.call('cuMemsetD32_v2',dst,U(0),S(258))
            dev.launch(fn,(((w<<n)+255)//256,1,1),[ptr,U(n),U(w),dst])
            v=(U*258)()
            dev.call('cuMemcpyDtoH_v2',C.byref(v),dst,S(C.sizeof(v)))
            dt=perf_counter()-t0
            assert v[256]==v[257]==0
            if n<=12:assert list(v)==cpu(f,n,w)
            if n<=21:assert sum(v[:64])==(1<<n)-1
            print(n,'sec',round(dt,4),'first skips',[(i,v[i+64],v[128+i]-1) for i in range(w) if v[64+i]][:4],flush=True)
            print('return',*v[:w])
            print('exact',*v[192:192+w])
            print('skips',*v[64:64+w])
    finally:
        dev.close()
if __name__=='__main__':main()
