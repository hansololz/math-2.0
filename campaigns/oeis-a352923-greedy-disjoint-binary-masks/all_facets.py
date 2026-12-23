"""Test t_j for all central words of weight up to 22 via sparse completion.
Use cached positions through s22. Position zero in this file means unseen.
"""
from array import array
from pathlib import Path
from time import perf_counter
from compress import Device, U, S, P, unpack
from sparse_inverse import candidates
from sparse_audit import read
import ctypes as C

kernel=r"""
extern "C" __global__ void check(unsigned *pos, unsigned base, unsigned n, unsigned limit, unsigned *out){
    unsigned x=base+blockIdx.x*blockDim.x+threadIdx.x;
    unsigned k=__popc(x);
    if(!x || k>limit || x>=n)return;
    unsigned before=0, hi=1u<<(31-__clz(x));
    for(unsigned j=1;j<=k;j++){
        unsigned y=0,free=~x;
        for(unsigned t=j;t;t>>=1){
            if(t&1)y|=free&-free;
            free&=free-1;
        }
        if(y>=(1u<<27)||!pos[y]){atomicAdd(out+5120,1);return;}
        if(pos[y]<=before)continue;
        before=pos[y];
        unsigned ix=k*32+j, count=0, rank=0;
        if(before<=pos[hi]){
            unsigned b=pos[x^hi];
            if(b && b<before)count=rank=1;
        }else{
            unsigned left=k;
            for(unsigned r=x;r;r&=r-1,left--){
                unsigned b=pos[x^(r&-r)];
                if(b && b<before){
                    count++;rank=max(rank,left);
                }
            }
        }
        if(count>j){atomicAdd(out+ix,1);atomicMin(out+1024+ix,x);}
        if(rank>j){atomicAdd(out+2048+ix,1);atomicMin(out+3072+ix,x);}
        if(count && count>out[4096+ix])atomicMax(out+4096+ix,count);
    }
}
"""

def control(n,cap,p):
    result=[0]*1024+[2**32-1]*1024+[0]*1024+[2**32-1]*1024+[0]*1025
    for x in range(1,n):
        k=x.bit_count()
        if k>cap:continue
        times=[p[x^(1<<i)] or 2**32 for i in reversed(range(x.bit_length())) if x>>i&1]
        last=0
        for j in range(1,k+1):
            t=p[unpack(x,j)]
            assert t
            if t<=last:continue
            last=t
            early=[i+1 for i,a in enumerate(times) if a<t]
            ix=k*32+j
            for off,metric in [(0,len(early)),(2048,max(early,default=0))]:
                if metric>j:
                    result[off+ix]+=1
                    result[off+1024+ix]=min(result[off+1024+ix],x)
            result[4096+ix]=max(result[4096+ix],len(early))
    return result

def main():
    pos=array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'pos22.bin').open('rb') as f:
        pos.fromfile(f,1<<27)
    D=read('sparse-m29.txt',22)
    assert D==read('sparse-b29.txt',22)
    v=set().union(*(candidates(k,k+1) for k in range(1,23)))
    assert v<=D.keys() and all(0<pos[y]==D[y][0]+1<=31036956 for y in v)
    assert all(pos[1<<i] for i in range(27))
    print('possible y',len(v),'latest index',max(pos[y]-1 for y in v))
    dev=Device()
    try:
        p=dev.alloc(4<<27)
        dev.call('cuMemcpyHtoD_v2',p,P(pos.buffer_info()[0]),S(4<<27))
        fn=dev.build(kernel,'check')
        out=dev.alloc(5121*4)
        for exp,cap in [(12,12),(15,10),(27,22)]:
            n=1<<exp
            init=(U*5121)(*([0]*1024+[2**32-1]*1024+[0]*1024+[2**32-1]*1024+[0]*1025))
            dev.call('cuMemcpyHtoD_v2',out,C.byref(init),S(C.sizeof(init)))
            batch=min(n,1<<22)
            start=perf_counter()
            for base in range(0,n,batch):
                dev.launch(fn,(batch//256,1,1),[p,U(base),U(n),U(cap),out])
                dev.call('cuMemcpyDtoH_v2',C.byref(init),out,S(C.sizeof(init)))
                assert init[5120]==0
            print('bits',exp,'weight',cap,'seconds',perf_counter()-start)
            if exp<=15:
                assert list(init)==control(n,cap,pos)
                print('CPU matches')
            print('count exceptions k,j,number,first',
                  [(i//32,i%32,init[i],init[i+1024]) for i in range(1024) if init[i]])
            misses=[(i//32,i%32,init[i+2048],init[i+3072]) for i in range(1024) if init[i+2048]]
            print('rank missed rows',len(misses),'first',misses[:8])
            if exp==27:
                for k in range(1,cap+1):
                    best=0;values=[]
                    for j in range(1,k+1):
                        best=max(best,init[4096+32*k+j])
                        values.append(best)
                    print(k,*values)
    finally:dev.close()
if __name__=='__main__':main()
