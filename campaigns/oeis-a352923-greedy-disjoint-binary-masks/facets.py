"""When are codimension-one submasks seen, compared with compatible terms?"""
from array import array
from pathlib import Path
import ctypes as C
from time import perf_counter
from check import greedy
from compress import Device, U, S, P, unpack

kernel = r"""
extern "C" __global__ void test(unsigned *p, unsigned N, unsigned *out){
    unsigned x=blockIdx.x*blockDim.x+threadIdx.x;
    if(!x || x>=N)return;
    unsigned k=__popc(x), before=0;
    for(unsigned j=1;j<=k;j++){
        unsigned q=0,t=~x;
        for(unsigned l=j;l;l>>=1){
            if(l&1)q+=t&-t;
            t&=t-1;
        }
        if(q>=(1u<<27)){atomicAdd(out+4096,1);return;}
        before=max(before,p[q]?p[q]:0xffffffff);
        unsigned r=0;
        for(unsigned y=x;y;y&=y-1){
            unsigned u=p[x^(y&-y)];
            if(!u || u>=p[x]){atomicAdd(out+4096,1);return;}
            r+=u<before;
        }
        unsigned idx=k*32+j;
        atomicMax(out+idx,r);
        if(r>j){atomicAdd(out+idx+1024,1);atomicMin(out+idx+2048,x);}
        if(before>=p[x] && j<k)atomicAdd(out+idx+3072,1);
    }
}
"""

def cpu(n,p):
    seq=greedy((1<<n)-1)
    pos={v:i+1 for i,v in enumerate(seq[:-1])}
    assert all(p[x]==t for x,t in pos.items())
    result=[0]*2048+[2**32-1]*1024+[0]*1025
    for x in range(1,1<<n):
        k=x.bit_count()
        faces=sorted(pos[x-(1<<i)] for i in range(n) if x>>i&1)
        first=0
        for j in range(1,k+1):
            first=max(first,pos.get(unpack(x,j),2**32-1))
            r=sum(t<first for t in faces)
            idx=k*32+j
            result[idx]=max(result[idx],r)
            if r>j:
                result[idx+1024]+=1
                result[idx+2048]=min(result[idx+2048],x)
            if first>=pos[x] and j<k:
                result[idx+3072]+=1
    return result

def main():
    pos=array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'pos22.bin').open('rb') as f:
        pos.fromfile(f,1<<27)
    d=Device()
    try:
        p=d.alloc(4<<27)
        d.call('cuMemcpyHtoD_v2',p,P(pos.buffer_info()[0]),S(4<<27))
        fn=d.build(kernel,'test')
        out=d.alloc(4097*4)
        for n in (10,12,22):
            start=perf_counter()
            init=(U*4097)(*([0]*2048+[2**32-1]*1024+[0]*1025))
            d.call('cuMemcpyHtoD_v2',out,C.byref(init),S(C.sizeof(init)))
            d.launch(fn,((1<<n)//256,1,1),[p,U(1<<n),out])
            d.call('cuMemcpyDtoH_v2',C.byref(init),out,S(C.sizeof(init)))
            print('n',n,'kernel and transfer',perf_counter()-start,'range',init[4096])
            assert not init[4096]
            if n<=12:
                assert list(init)==cpu(n,pos)
                print('CPU agrees')
            print('root failures',sum(init[3072:4096]))
            print('k, j, count, first',[(i//32,i%32,init[i+1024],init[i+2048]) for i in range(1024) if init[i+1024]])
            if n==22:
                for k in range(1,n+1):
                    print(k,*init[32*k+1:32*k+k+1])
    finally:
        d.close()

if __name__=='__main__':main()
