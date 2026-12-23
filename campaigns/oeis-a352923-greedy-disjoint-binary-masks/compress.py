"""Generalized question: delete the zero places corresponding to the source mask."""
from escapes import data
from collections import Counter
from pathlib import Path
import ctypes as C
from time import perf_counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'oeis-a256174-boomerang-fractions'))
try:
    from band_cuda import Device,U,S,P
finally:
    sys.path.pop(0)

def pack(x,y):
    assert not x&y
    while x:
        b=x&-x
        y=(y&(b-1))|((y>>1)&-b)
        x=(x-b)>>1
    return y

def unpack(x,v):
    # Put the bits of v in the zero places of x.
    b=1
    while x:
        if x&1:v=(v&(b-1))|((v&-b)<<1)
        x>>=1
        b*=2
    return v

kernel=r"""
extern "C" __global__ void compress(unsigned *f, unsigned N,unsigned *out){
    unsigned x=blockIdx.x*blockDim.x+threadIdx.x;
    if(x>=N)return;
    unsigned k=__popc(x),g=(32-__clz(x))-k;
    unsigned m=(1u<<k)-1, z=f[x],c=0;
    if((x&z)||z==0){atomicAdd(out+4096,1);return;}
    while(z){
        unsigned b=z&-z;
        c|=b>>__popc(x&(b-1));
        z-=b;
    }
    unsigned a=k*32+g;
    atomicMin(out+a,c);
    if(c<k)atomicAdd(out+1024+a,1);
    if(c<(f[m]>>k))atomicAdd(out+2048+a,1);
    if(c<=k+g)atomicAdd(out+3072+a,1);
}
"""

def cpu(f,n):
    a=[2**32-1]*1024+[0]*3073
    for x in range(1<<n):
        k=x.bit_count()
        g=x.bit_length()-k
        j=k*32+g
        u=pack(x,f[x])
        assert unpack(x,u)==f[x]
        a[j]=min(a[j],u)
        a[1024+j]+=int(u<k)
        a[2048+j]+=int(u<f[(1<<k)-1]>>k)
        a[3072+j]+=int(u<=k+g)
    return a

def main():
    f=data(27)
    dev=Device()
    try:
        fn=dev.build(kernel,'compress')
        ptr=dev.alloc(4<<27)
        dst=dev.alloc(4*4097)
        dev.call('cuMemcpyHtoD_v2',ptr,P(f.buffer_info()[0]),S(4<<27))
        for n in [12,17,27]:
            dev.call('cuMemsetD32_v2',dst,U(0),S(4097))
            dev.call('cuMemsetD32_v2',dst,U(2**32-1),S(1024))
            t0=perf_counter()
            dev.launch(fn,((1<<n)//256,1,1),[ptr,U(1<<n),dst])
            v=(U*4097)()
            dev.call('cuMemcpyDtoH_v2',C.byref(v),dst,S(C.sizeof(v)))
            print('width',n,'kernel and transfer',perf_counter()-t0,flush=True)
            assert not v[4096]
            if n<27:assert list(v)==cpu(f,n)
            for off in (1024,2048,3072):
                print(off,sum(v[off:off+1024]),[(j//32,j%32,v[off+j]) for j in range(1024) if v[off+j]][:16])
            if n==27:
                for k in range(1,28):print(k,*v[k*32:k*32+28-k])
    finally:
        dev.close()
if __name__=='__main__':main()
