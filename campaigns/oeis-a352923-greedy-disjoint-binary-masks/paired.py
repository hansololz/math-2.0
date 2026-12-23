"""Failure search for a narrower relaxation. Only a nonmultiple above the
low interval may take the second smallest compatible unused low word. Keep
its bit length, prefix closure and global strict submask order on successors.
Thus the first eligible quotient is retained for every low source at every
width. This still changes the actual numerical greedy rule.
"""
import sys
from time import perf_counter
from collections import Counter
import ctypes as C
from tie_scan import Device, U, S

code=r"""
#define USED(z) (seen[((z)>>5)*cnt+t] & (1u<<((z)&31)))
#define TAG(z) tag[(z)*cnt+t]
extern "C" __global__ void path(unsigned n,unsigned cnt,unsigned seed,unsigned rate,
                               unsigned *seen,unsigned *tag,unsigned *out){
    unsigned t=blockIdx.x*blockDim.x+threadIdx.x;
    if(t>=cnt)return;
    const unsigned N=1u<<n,M=N-1;
    unsigned x=0,h=1,prev=0,changes=0;
    for(unsigned s=0;s<20*N;s++){
        if(USED(x)){out[t]=0xffffffff;return;}
        seen[(x>>5)*cnt+t]|=1u<<(x&31);
        unsigned w=(h-1)^x;
        if(USED(w))w=h;
        else for(unsigned b=h>>1;b;b>>=1)
            if((b&w) && !USED(w-b))w-=b;
        if(x==M){
            out[t]=(prev>>n)*64+(w>>n);
            out[t+cnt]=s;
            out[t+2*cnt]=changes;
            return;
        }
        unsigned v=w;
        if(x>=N && (x&M) && w<N){
            // TAG(w)-1 is the intersection of sources that skipped w.
            // Reject a possible superset if taking w. Extra rejections are safe.
            unsigned old=TAG(w);
            bool forced=old && ((old-1)&x)==old-1;
            unsigned a=seed+t+0x9e3779b9u*s;
            a=(a^(a>>16))*0x7feb352du;
            a=(a^(a>>15))*0x846ca68bu;
            a^=a>>16;
            if(forced || (a&255)<rate){
                unsigned y=w;
                do{y=((y|x)+1)&~x;}while(y<N && USED(y));
                if(y<N && __clz(y)==__clz(w)){
                    unsigned z=y;
                    while(z && USED(y-(z&-z)))z&=z-1;
                    if(!z){
                        unsigned other=TAG(y);
                        if(!other || ((other-1)&x)!=other-1){
                            TAG(w)=1+(old?((old-1)&x):x);
                            v=y;changes++;
                        }
                    }
                }
            }
            if(forced && v==w)return;
        }
        if(v==h)h*=2;
        if(h>64*N)break;
        prev=x;x=v;
    }
    out[t]=0xffffffff;
}
"""

def check(n,seed,rate,show=False):
    N=1<<n
    x=0
    log={}
    tag={}
    changes=[]
    mask=2**32-1
    for s in range(20*N):
        assert x not in log
        w=1
        while w in log or w&x or w==x:
            w=((w|x)+1)&~x
        v=w
        if x>=N and x%N and w<N:
            old=tag.get(w)
            forced=old is not None and old&x==old
            a=(seed+0x9e3779b9*s)&mask
            a=((a^(a>>16))*0x7feb352d)&mask
            a=((a^(a>>15))*0x846ca68b)&mask
            a^=a>>16
            if forced or (a&255)<rate:
                y=((w|x)+1)&~x
                while y in log:
                    y=((y|x)+1)&~x
                if y.bit_length()==w.bit_length() and all(y^(1<<i) in log for i in range(n) if y>>i&1):
                    if y not in tag or tag[y]&x!=tag[y]:
                        v=y
                        tag[w]=tag.get(w,x)&x
                        changes.append((x,w,v))
            if forced and v==w:
                return 0,0,0
        assert not x&v and v not in log
        for i in range(x.bit_length()):
            if x>>i&1:
                assert log[x^(1<<i)]<v
        log[x]=v
        if x==N-1:
            if show:
                print('witness',n,rate,seed,prev//N,v//N,s,len(changes),changes[:3],flush=True)
            return prev//N*64+v//N,s,len(changes)
        prev,x=x,v
    raise ValueError('CPU length')

def main(n,total,mins,start,*rates):
    assert 3<=n<=14 and total and start+total<=1<<32 and all(0<=r<=256 for r in rates)
    deadline=perf_counter()+60*mins
    d=Device()
    try:
        fn=d.build(code,'path')
        batch=min(16384,1<<(25-n))
        seen=d.alloc(8*batch*(1<<n))
        tag=d.alloc(4*batch*(1<<n))
        out=d.alloc(12*batch)
        track={}
        for rate in rates:
            begin=last=perf_counter()
            valid=smaller=misses=0
            best=0
            bestmax=(100,100)
            for off in range(start,start+total,batch):
                if perf_counter()>=deadline:
                    print('time cap',n,rate,off,flush=True)
                    return
                cnt=min(start+total-off,batch)
                r=(U*(3*cnt))()
                for dst,size in ((seen,2*cnt*(1<<n)),(tag,cnt*(1<<n)),(out,3*cnt)):
                    d.call('cuMemsetD32_v2',dst,U(0),S(size))
                d.launch(fn,((cnt+255)//256,1,1),[U(n),U(cnt),U(off),U(rate),seen,tag,out])
                d.call('cuMemcpyDtoH_v2',C.byref(r),out,S(C.sizeof(r)))
                assert max(r[:cnt])<4096
                if off==start:
                    for j in range(min(3,cnt)):
                        assert tuple(r[j::cnt])==check(n,off+j,rate),(n,rate,off+j,tuple(r[j::cnt]))
                for j in range(cnt):
                    if not r[j]:continue
                    m,p=divmod(r[j],64)
                    valid+=1
                    if p<n:smaller+=1
                    best=max(best,r[j+cnt*2])
                    if (max(m,p),p)<bestmax:
                        bestmax=max(m,p),p
                        track[rate]=off+j
                    if max(m,p)<n:
                        if not misses:
                            assert tuple(r[j::cnt])==check(n,off+j,rate,True)
                        misses+=1
                if misses or perf_counter()-last>90 or off+cnt==start+total:
                    print('n',n,'rate',rate,'start',start,'tested',off+cnt-start,'pass',valid,
                          'max changed',best,'p<n',smaller,'r<n',misses,'best',bestmax,
                          track.get(rate),'secs',round(perf_counter()-begin,2),flush=True)
                    last=perf_counter()
                if misses:return
    finally:
        d.close()

if __name__=='__main__':main(*map(int,sys.argv[1:]))
