"""Check extremal neighbours of both endpoints of the saved low-source edges."""
from escapes import data
from compress import Device,P,S,U
import ctypes as C
from time import perf_counter

source=r"""
extern "C" __global__ void scan(unsigned *f,unsigned *stats,unsigned pass){
    unsigned x=blockIdx.x*blockDim.x+threadIdx.x, y=f[x];
    unsigned k=__popc(x), l=__popc(y);
    if(!y || (x&y)){atomicAdd(stats+256,1);return;}
    if(pass==0){
        atomicMin(stats+k,y);
        atomicMin(stats+32+l,x);
    }else{
        if(stats[k]==y)stats[64+k]=x;
        if(stats[32+l]==x)stats[96+l]=y;
        if(stats[k]!=y)atomicMin(stats+128+k,y);
        if(stats[32+l]!=x)atomicMin(stats+160+l,x);
        if((unsigned long long)y<((unsigned long long)k<<k))atomicAdd(stats+192+k,1);
        if((unsigned long long)x<((unsigned long long)(l-1)<<l))atomicAdd(stats+224+l,1);
    }
}
"""

def scalar(f,n):
    v=[2**32-1]*192+[0]*65
    for x in range(1<<n):
        y=f[x]
        assert y and not x&y
        k=x.bit_count()
        l=y.bit_count()
        for i,a,b in [(k,y,x),(l+32,x,y)]:
            if a<v[i]:
                v[i+128],v[i],v[i+64]=v[i],a,b
            else:v[i+128]=min(v[i+128],a)
        v[192+k]+=y<k<<k
        v[224+l]+=x<(l-1)<<l
    return v

def main():
    f=data(27)
    dev=Device()
    try:
        fn=dev.build(source,'scan')
        ptr=dev.alloc(4<<27)
        out=dev.alloc(257*4)
        dev.call('cuMemcpyHtoD_v2',ptr,P(f.buffer_info()[0]),S(4<<27))
        for n in (12,17,27):
            t=perf_counter()
            a=(U*257)(*([2**32-1]*192+[0]*65))
            dev.call('cuMemcpyHtoD_v2',out,C.byref(a),S(C.sizeof(a)))
            for j in range(2):
                dev.launch(fn,((1<<n)//256,1,1),[ptr,out,U(j)])
            dev.call('cuMemcpyDtoH_v2',C.byref(a),out,S(C.sizeof(a)))
            print('n',n,'seconds',perf_counter()-t,'errors',a[256],'misses',sum(a[192:256]))
            if n<27:assert list(a)==scalar(f,n)
            assert not a[256] and not sum(a[192:256])
        for k in range(1,28):
            print('min',k,*[a[k+j] for j in (0,64,128,32,96,160)])
    finally:dev.close()

if __name__=='__main__':main()
