"""Test average row labels on the last dyadic intervals of low inputs."""
from compress import C,U,P,S,Device,sys,perf_counter,data
from audit import profiles
code=r"""
extern "C" __global__ void means(unsigned *f,unsigned *res,unsigned n,unsigned count,unsigned all){
    unsigned d=threadIdx.x+blockIdx.x*blockDim.x;
    unsigned N=1u<<n,M=N-1;
    if(d>=count)return;
    if(d<N){
        unsigned k=d?32-__clz(d):0;
        unsigned y=f[M-d];
        atomicAdd(res+k,y>>n);
        atomicAdd(res+k+32,(y>>n)+!!(y&M));
    }
    if(all && f[d]<N){
        unsigned x=d&M;
        unsigned k=x?32-__clz(x):0;
        atomicAdd(res+k+64,1u);
    }
}
"""

def main(stop):
    assert 1<=stop<=27
    start=perf_counter()
    t,m,u,r,b,p,first=profiles("b")
    size=1<<27
    f=data(27)
    dev=Device()
    try:
        fn=dev.build(code,'means')
        src=dev.alloc(4*size)
        dev.call('cuMemcpyHtoD_v2',src,P(f.buffer_info()[0]),S(4*size))
        dst=dev.alloc(4*96)
        for n in range(1,stop+1):
            N=1<<n;M=N-1
            allrows=t[n]['max']<size
            count=t[n]['max']+1 if allrows else N
            dev.call('cuMemsetD32_v2',dst,U(0),S(96))
            dev.launch(fn,((count+255)//256,1,1),[src,dst,U(n),U(count),U(allrows)])
            buf=(U*96)()
            dev.call('cuMemcpyDtoH_v2',C.byref(buf),dst,S(4*96))
            if n<=15:
                test=[0]*96
                for d in range(N):
                    test[d.bit_length()]+=f[M-d]//N
                    test[d.bit_length()+32]+=(f[M-d]+M)//N
                y=0
                while y!=M:
                    if f[y]<N:test[(y%N).bit_length()+64]+=1
                    y=f[y]
                assert test==list(buf)
            assert sum(buf[:32])==sum(v[0] for v in r[n].values())
            assert sum(buf[64:])==(M if allrows else 0)
            totals=[];best=[]
            for k in range(n+1):
                w=1<<k
                a,h,g=[sum(buf[j:j+k+1]) for j in (0,32,64)]
                assert h==a+w-sum(1 for _,(_,_,x,_) in m[n].items() if M-w<x<=M)-1
                if allrows:assert a<=g
                totals.append((a/w+k-n,k))
                best.append((h/w+k-n,k))
                print('mean',n,k,a,h,g if allrows else -1,(n-k)*w)
            print('minimum',n,min(totals),min(best),'deficits',[(k,round(-v,5)) for v,k in totals if v<0],flush=True)
            assert perf_counter()-start<180
    finally:dev.close()
if __name__=='__main__':main(int(sys.argv[1]))
