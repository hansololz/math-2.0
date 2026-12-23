"""Random choices at exact departures in the projected contiguous-height game."""
import sys
from collections import Counter
import ctypes as C
from time import perf_counter
from tie_scan import Device,U,S
from tree_game import literal

source=r"""
__device__ unsigned mix(unsigned a){
    a=(a^(a>>16))*0x7feb352du;
    a=(a^(a>>15))*0x846ca68bu;
    return a^(a>>16);
}
#define H(x) heights[(x)*cnt+t]
extern "C" __global__ void scan(unsigned n,unsigned cnt,unsigned first,unsigned mode,
                               unsigned char *heights,unsigned *out){
    unsigned t=blockIdx.x*blockDim.x+threadIdx.x;
    if(t>=cnt)return;
    const unsigned N=1u<<n,M=N-1;
    unsigned d=M,jumps=0,restriction=mode>>20;
    mode&=0xfffffu;
    long long sum=N,minsum=N;
    for(unsigned s=1;s<N;s++){
        unsigned h=H(d);
        if(!d||h>=57)return;
        unsigned x=d;
        if(h==0)x=M-d;
        else for(unsigned b=N/2;b;b/=2)
            if((x&b)&&H(x^b)==h)x-=b;
        H(d)=255;
        if(x==d){
            jumps++;
            unsigned seed=mix(first+t+s*0x9e3779b9u);
            unsigned best=0xffffffffu;
            for(unsigned a=0;a<N;a++){
                unsigned q=H(a);
                if(q>0 && q<58 && (!(restriction&1)||!(q&1)) &&
                   (!(restriction&2)||q+2>=h) && (!(restriction&4)||q>1) &&
                   (!(restriction&8)||q<=(h+2))){
                    unsigned v=mix(seed+a);
                    unsigned cost=mode*q+(v&65535u);
                    if(cost<best){best=cost;x=a;}
                }
            }
            if(x==d){out[t]=255;return;}
            unsigned q=H(x);
            unsigned rotate=seed%n;
            for(unsigned j=0;j<n;j++){
                unsigned b=1u<<((j+rotate)%n);
                if((x&b)&&H(x^b)==q)x-=b;
            }
        }
        unsigned g=H(x);
        if(g>=57)return;
        H(x)=g+1;
        sum+=(1ll<<g)-(1ll<<h);
        minsum=sum<minsum?sum:minsum;
        d=x;
        for(unsigned b=N/2;b;b/=2)
            if(!(d&b) && H(d|b)!=255)d|=b;
    }
    if(d!=0 || sum!=(1ll<<H(0)))return;
    out[t]=H(0);
    out[t+cnt]=minsum;
    out[t+2*cnt]=jumps;
}
"""
def mix(a):
    a&=0xffffffff
    a=(a^(a>>16))*0x7feb352d&0xffffffff
    a=(a^(a>>15))*0x846ca68b&0xffffffff
    return a^(a>>16)

def check(n,mode,i,show=False,save=None):
    N=1<<n
    U=set(range(N))
    d=N-1
    g=[0]*N
    restriction=mode>>20
    mode&=0xfffff
    trace=[]
    for s in range(1,N):
        U.remove(d)
        y=N-1-d if not g[d] else next(a for a in range(d+1) if a&d==a and g[a]==g[d])
        if y==d:
            rand=mix(i+s*0x9e3779b9)
            valid=[a for a in U if g[a] and (not restriction&1 or not g[a]%2)
                   and (not restriction&2 or g[a]+2>=g[d]) and (not restriction&4 or g[a]>1)
                   and (not restriction&8 or g[a]<=g[d]+2)]
            if not valid:return (255,0,0)
            y=min(valid,key=lambda a:(mode*g[a]+(mix(rand+a)&65535),a))
            order=[(j+rand)%n for j in range(n)]
            y=min((x for x in U if x&y==x and g[x]==g[y]),
                  key=lambda x:tuple(x>>b&1 for b in order))
            trace.append(y)
        g[y]+=1
        d=max(a for a in U if a&y==y)
    p,lo,h,losses=literal(n,trace)
    if save:
        from pathlib import Path
        Path(__file__).with_name(save).write_text(" ".join(map(str,[n]+trace))+"\n",encoding="ascii")
    if show:print('path',n,mode,i,p,lo,h,'first',trace[:10],'last',trace[-10:],'losses',losses[-4:],flush=True)
    return p,lo,h

def main(n,total,minutes,*modes):
    assert 4<=n<=13 and 0<total<=2**31 and all(0<=m<16<<20 for m in modes)
    start=perf_counter()
    dev=Device()
    try:
        fn=dev.build(source,'scan')
        batch=32768
        heights=dev.alloc(batch<<n)
        out=dev.alloc(batch*12)
        for mode in modes:
            counts=Counter();low=(1<<n,0)
            for off in range(0,total,batch):
                if perf_counter()>start+60*minutes:
                    print('time cap',n,mode,off,counts,flush=True)
                    return
                cnt=min(total-off,batch)
                data=(U*(3*cnt))()
                dev.call('cuMemsetD32_v2',heights,U(0),S(cnt<<(n-2)))
                dev.call('cuMemsetD32_v2',out,U(0),S(3*cnt))
                dev.launch(fn,((cnt+255)//256,1,1),[U(n),U(cnt),U(off),U(mode),heights,out])
                dev.call('cuMemcpyDtoH_v2',C.byref(data),out,S(C.sizeof(data)))
                if not off:
                    for j in range(min(2,cnt)):
                        assert tuple(data[j::cnt])==check(n,mode,j)
                values=data[:cnt];lows=data[cnt:2*cnt]
                counts.update(values)
                if min(lows)>0 and min(lows)<low[0]:low=(min(lows),off+lows.index(min(lows)))
                if min(values)<n:
                    i=values.index(min(values))
                    print('first failed batch',n,off,flush=True)
                    assert tuple(data[i::cnt])==check(n,mode,i+off,True)
                    break
            print(n,mode,sum(counts.values()),sorted(counts.items())[:5],low,round(perf_counter()-start,2),flush=True)
            if low[0]<(1<<(n-1)):
                assert check(n,mode,low[1],True)[1]==low[0]
    finally:dev.close()

if __name__=='__main__':main(*map(int,sys.argv[1:]))
