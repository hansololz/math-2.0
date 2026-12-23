"""Classify the last two high quotients before a low return."""
from compress import C,U,P,S,Device,sys,perf_counter,data
from audit import profiles
from collections import Counter

code=r"""
extern "C" __global__ void odd_tail(unsigned *f,unsigned *out,unsigned size,unsigned n){
    unsigned x=threadIdx.x+blockIdx.x*blockDim.x;
    unsigned N=1u<<n,M=N-1;
    if(x<N || x>=size)return;
    unsigned y=f[x];
    if(y<N || y>=size)return;
    unsigned z=f[y];
    if(z>=N)return;
    unsigned a=x>>n,b=y>>n;
    if(a>=64 || b>=64 || (x&y) || (y&z)){
        atomicAdd(out+32768,1);return;
    }
    unsigned t=8*(64*a+b);
    atomicAdd(out+t,1);
    if((y&M)==0)atomicAdd(out+t+1,1);
    if((y&M)+z==M)atomicAdd(out+t+2,1);
    if(((x|y)&M)==M)atomicAdd(out+t+3,1);
    atomicMin(out+t+4,x);
    if((y&M)+z!=M)atomicMin(out+t+5,x);
    if((y&M)==0)atomicMin(out+t+6,x);
    if((f[M-(y&M)]>>n)<b)atomicAdd(out+t+7,1);
}
"""

def control(f,n):
    x=0;N=1<<n;M=N-1
    count=Counter()
    while x!=M:
        y=f[x];z=f[y]
        if min(x,y)>=N and z<N:
            a=x//N;b=y//N
            for j,g in [(0,True),(1,y%N==0),(2,y%N+z==M),(3,x%N+y%N==M),(7,f[M-y%N]//N<b)]:
                count[a,b,j]+=int(g)
        x=y
    return count

def main(stop):
    assert 3<=stop<=22
    start=perf_counter()
    t,m,u,r,b,p,first=profiles('b')
    size=1<<27
    f=data(27);d=Device()
    try:
        fn=d.build(code,'odd_tail')
        src=d.alloc(size*4)
        d.call('cuMemcpyHtoD_v2',src,P(f.buffer_info()[0]),S(size*4))
        out=d.alloc(4*32769)
        for n in range(1,stop+1):
            assert t[n]['max']<size
            control_counts=control(f,n) if n<=14 else None
            buf=(U*32769)()
            for a in range(4096):
                for j in (4,5,6):buf[8*a+j]=2**32-1
            d.call('cuMemcpyHtoD_v2',out,P(C.addressof(buf)),S(C.sizeof(buf)))
            limit=t[n]['max']+1
            d.launch(fn,((limit+255)//256,1,1),[src,out,U(size),U(n)])
            d.call('cuMemcpyDtoH_v2',C.byref(buf),out,S(C.sizeof(buf)))
            assert not buf[32768]
            H=Counter();E=Counter();viol=[];odd=[]
            for i in range(4096):
                a,b=divmod(i,64)
                v,w,c,g,x,l,j,s=buf[8*i:8*i+8]
                if control_counts is not None:
                    assert [v,w,c,g,s]==[control_counts[a,b,k] for k in (0,1,2,3,7)]
                if not v:continue
                H[b]+=v;E[b]+=s
                print('tail',n,a,b,v,w,c,g,x,l,j,s)
                if w and a>=(b&-b):viol.append((a,b,j))
                if b&1:odd.append((a,b,v,c,g,l))
            assert all(H[j]==A[3] and E[j]==A[4] for j,A in r[n].items())
            assert set(H)<=set(r[n])
            print('summary',n,'mult',viol,'odd',odd,flush=True)
            assert perf_counter()-start<180
    finally:d.close()
if __name__=='__main__':main(int(sys.argv[1]))
