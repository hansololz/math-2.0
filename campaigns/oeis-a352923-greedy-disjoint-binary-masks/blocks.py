"""Block transition counts, comparison overlaps, and hole lengths.
Use the previously saved successor function on [0,2^27). Emit integer counts.
"""
from compress import C,U,P,S,Device,sys,perf_counter,data
from audit import profiles
from math import comb

kernel=r"""
extern "C" __global__ void blocks(unsigned *f,unsigned *out,unsigned n){
    out+=129*blockIdx.y;
    unsigned w=threadIdx.x+blockIdx.x*blockDim.x,a=blockIdx.y;
    unsigned N=1u<<n,M=N-1;
    if(w>=N)return;
    unsigned x=a*N+w,y=f[x],b=y>>n;
    if((x&y)||!y){atomicAdd(out+128,1);return;}
    atomicAdd(out+min(32u,b),1);
    if(w+(y&M)==M) atomicAdd(out+33+min(32u,b),1);
    if(!b && a){
        unsigned g=f[M-w]>>n;
        if(g==a){atomicAdd(out+128,1);return;}
        if(g<a){
            atomicAdd(out+66+(a-g),1);
            if(y!=M-w)atomicAdd(out+99,1);
            if((a&1)||g+1<a)atomicMin(out+100,w);
        }
    }
}
"""

def cpu(f,n,a):
    N=1<<n;M=N-1
    t=[0]*129;t[100]=2**32-1
    for w,y in enumerate(f[N*a:N*(a+1)]):
        b=y//N
        t[min(32,b)]+=1
        if w+y%N==M:t[33+min(32,b)]+=1
        if b==0 and a:
            g=f[M-w]//N
            if g<a:
                t[66+a-g]+=1
                t[99]+=int(y!=M-w)
                if a%2 or g+1<a:t[100]=min(t[100],w)
    return t

def run(end):
    assert 5<=end<=23
    start=perf_counter()
    f=data(end+4)
    trie,_,_,rows,*_=profiles('b')
    device=Device()
    try:
        fn=device.build(kernel,'blocks')
        src=device.alloc(4*len(f))
        out=device.alloc(4*129*32)
        device.call('cuMemcpyHtoD_v2',src,P(f.buffer_info()[0]),S(4*len(f)))
        old=None
        for n in range(1,end+1):
            N=1<<n
            L=min(len(f)//N,32)
            buf=(U*(129*L))()
            for a in range(L):buf[a*129+100]=2**32-1
            device.call('cuMemcpyHtoD_v2',out,P(C.addressof(buf)),S(C.sizeof(buf)))
            device.launch(fn,((N+255)//256,L,1),[src,out,U(n)])
            device.call('cuMemcpyDtoH_v2',C.byref(buf),out,S(C.sizeof(buf)))
            F=[list(buf[129*a:129*(a+1)]) for a in range(L)]
            for a,t in enumerate(F):
                assert t[128]==0 and sum(t[:33])==N
                if n<=13:assert cpu(f,n,a)==t
                if a:
                    B,T,I,H,E=rows[n].get(a,(0,)*5)
                    assert sum(t[67:99])==E and t[0]==I
                    if E:print('gap',n,a,E,[(i,t[66+i]) for i in range(1,32) if t[66+i]],'strict',t[99],'example',t[100])
                for b in range(L):
                    assert t[33+b]<=comb(n,n//2)
                    if a&b:assert not t[b]
                    if old is not None and max(2*a,2*b)+1<len(old):
                        assert t[b]==old[2*a][2*b]+old[2*a+1][2*b]+old[2*a][2*b+1]
                if a<=8:print('row',n,a,*t[:9])
            overlap={}
            for k in range(L):
                tot=0
                for a in range(k+1):
                    e=sum(F[i][a] for i in range(k+1))-sum(F[a][:k+1])
                    assert e<=sum(F[i][33+a] for i in range(k+1))
                    tot+=e
                    if not k&a:
                        s=sum(F[a][:k+1])+sum(F[k][:a+1])-N
                        assert s>=0 and (s==0 or (k|a)&((k|a)+1))
                        overlap[a,k]=s
                assert tot==0
            print('summary',n,'48',overlap[4,8],'ratio',overlap[4,8]/N,'F48',F[4][8],'F84',F[8][4],
                  'others',[(k,v) for k,v in overlap.items() if k[0]<=4 and k[1]<=8 and k!=(4,8) and v],flush=True)
            old=F
            assert perf_counter()-start<180
    finally:
        device.close()
if __name__=='__main__':run(int(sys.argv[1]))
