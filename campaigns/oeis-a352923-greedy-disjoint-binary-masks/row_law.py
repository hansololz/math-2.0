"""Check the block reversal, opposite-residue intersection and product estimates."""
from compress import C,U,P,S,Device,sys,perf_counter,data
from audit import profiles
from math import isqrt

code=r"""
extern "C" __global__ void row_law(unsigned *f,unsigned *out,unsigned n,unsigned limit){
    unsigned v=threadIdx.x+blockIdx.x*blockDim.x;
    const unsigned N=1u<<n,M=N-1;
    if(v>=N)return;
    const unsigned i=blockIdx.y;
    unsigned y=f[i*N+v],j=y>>n;
    out+=i*128;
    bool exact=v+(y&M)==M;
    bool drop=false;
    if(y<limit){
        unsigned k=f[y]>>n;
        drop=k<i;
        if(!exact && k>i)atomicAdd(out+127,1);
    }
    if(exact)atomicAdd(out+124,1);
    if(drop && !exact)atomicAdd(out+125,1);
    if(y>=limit)atomicAdd(out+126,1);
    if(j<16){
        unsigned h=f[j*N+(M-v)]>>n;
        atomicAdd(out+j,1);
        if(exact||drop)atomicAdd(out+16+j,1);
        if(h>i)atomicAdd(out+32+j,1);
        if(h==i || (i&j))atomicAdd(out+127,1);
        if(!exact && !drop && (h<=i || (f[i*N+(M-(y&M))]>>n)<=j))
            atomicAdd(out+127,1);
    }else atomicAdd(out+48,1);
}
"""

def cpu(f,n,i):
    N=1<<n;M=N-1
    c=[0]*128
    for v in range(N):
        y=f[i*N+v];j=y//N
        exact=y%N==M-v
        drop=f[y]//N<i
        if exact:c[124]+=1
        elif drop:c[125]+=1
        if j>=16:c[48]+=1;continue
        c[j]+=1
        if exact or drop:c[j+16]+=1
        if f[j*N+M-v]//N>i:c[j+32]+=1
    return c

def run(last):
    assert 1<=last<=23
    srcsize=1<<27
    start=perf_counter()
    t,*_=profiles("b")
    f=data(27)
    dev=Device()
    try:
        fn=dev.build(code,'row_law')
        src=dev.alloc(srcsize*4)
        dev.call('cuMemcpyHtoD_v2',src,P(f.buffer_info()[0]),S(srcsize*4))
        out=dev.alloc(4*16*128)
        for n in range(1,last+1):
            N=1<<n
            complete=t[n+4]['max']<srcsize
            buf=(U*(16*128))()
            dev.call('cuMemsetD32_v2',out,U(0),S(16*128))
            dev.launch(fn,((N+255)//256,16,1),[src,out,U(n),U(srcsize)])
            dev.call('cuMemcpyDtoH_v2',C.byref(buf),out,S(C.sizeof(buf)))
            rows=[list(buf[128*i:128*(i+1)]) for i in range(16)]
            for i,A in enumerate(rows):
                assert sum(A[:16])+A[48]==N and not A[127]
                if complete:assert A[126]==0
                if n<=13:assert A==cpu(f,n,i)
                K=A[124]+A[125]
                tot=defect=positive=0
                for j,B in enumerate(rows):
                    if i&j:
                        assert A[j]==B[i]==0
                        continue
                    L=N-sum(A[:j])
                    R=N-sum(B[:i])
                    omega=A[32+j]+B[32+i]
                    assert 2*(A[j]-A[16+j])<=omega<=A[j]+B[i]
                    assert N*omega<=L*R
                    assert L+R<=N+omega
                    assert A[j]-A[16+j]<=B[i]
                    assert B[i]-B[16+i]<=A[j]
                    tot+=abs(A[j]-B[i])
                    defect+=abs(2*A[j]-omega)
                    positive+=max(0,2*A[j]-omega)
                    if (i,j) in ((0,1),(1,2),(2,4),(4,8),(8,4),(7,8)):
                        print('cell',n,i,j,A[j],B[i],L,R,omega,A[16+j],L*R-N*omega)
                assert positive<=2*K
                if complete:assert tot<=2*K and defect<=3*K
                if complete and i:
                    assert K<=A[124]+sum(v[124] for v in rows[:i])
                print('row',n,i,A[124],A[125],A[126],tot,defect)
            print('width',n,'complete',complete,'exact',sum(v[124] for v in rows),'drop',sum(v[125] for v in rows),'seconds',round(perf_counter()-start,2),flush=True)
            assert perf_counter()<start+240
    finally:dev.close()

if __name__=='__main__':run(int(sys.argv[1]))
