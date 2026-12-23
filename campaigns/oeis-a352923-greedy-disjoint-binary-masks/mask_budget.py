"""Check the discounted inequality until the first k compatible words are present.
One thread per complementary pair. p is the one-based position table.
"""
from cuts import (array,Path,C,sys,perf_counter,greedy,unpack,
                  Device,U,P,S,kernels,masks)
from compress import pack

source=kernels[:kernels.index('extern "C" __global__ void events')]+r"""
extern "C" __global__ void invert(unsigned *p,unsigned *seq){
    unsigned i=blockIdx.x*blockDim.x+threadIdx.x;
    if(p[i])seq[p[i]-1]=i;
}
extern "C" __global__ void fees(unsigned *p,unsigned *seq,unsigned K,unsigned k,unsigned len,int *delta){
    unsigned i=threadIdx.x+blockIdx.x*blockDim.x;
    if(i>=(1u<<k))return;
    unsigned d=i;
    for(unsigned skip=~K & ((1u<<(32-__clz(K)))-1);skip;skip&=skip-1){
        unsigned bit=skip&-skip;
        d=(d&(bit-1))|((d&-bit)<<1);
    }
    unsigned a=p[d], b=p[K-d];
    if(a>=b || a>len)return;
    delta[a-1]=-1;
    unsigned h=1;
    for(;h<k;h++){
        unsigned t=num(p,d+outside(K,h));
        if(t>=b || t>len)break;
        if(t>a && (seq[t-2]&~K))delta[t-1]=1<<h;
        a=max(a,t);
    }
    if(b<=len){
        bool exact=d && h<k && num(p,d+outside(K,h))==b+1;
        delta[b-1]=exact?-(1<<h):-1;
    }
}
"""+kernels[kernels.index('__device__ Summary append'):]

def reference(K,seq,stop):
    k=K.bit_count()
    net=low=worst=0
    seen=set()
    g={}
    for j,x in enumerate(seq[:stop]):
        worst=min(worst,net)
        d=x&K
        if x==d:
            low=min(low,net)
            if x!=K:
                h=g.get(K-d,0)
                if h and h<k and seq[j+1]&K==K-d:
                    assert pack(K,seq[j+1]&~K)==h
                    net-=1<<h
        elif K-d not in seen and seq[j-1]&~K:
            h=g.get(d,0)
            if h<k and d+unpack(K,h)==x:
                net+=1<<h
        seen.add(x)
        h=g.get(d,0)
        while h<k and d+unpack(K,h) in seen:h+=1
        g[d]=h
    return net,low,worst

def evaluate(dev,fees,group,p,seq,delta,buffers,K,length):
    k=K.bit_count()
    dev.call('cuMemsetD32_v2',delta,U(0),S(length))
    dev.launch(fees,(((1<<k)+255)//256,1,1),[p,seq,U(K),U(k),U(length),delta])
    first=1
    prev,nxt=buffers
    while True:
        m=2048 if first else 256
        blocks=(length+m-1)//m
        dev.launch(group,(blocks,1,1),[delta,U(length),prev,nxt,U(first)])
        prev,nxt=nxt,prev
        length=blocks
        first=0
        if blocks==1:break
    v=(C.c_int64*3)()
    dev.call('cuMemcpyDtoH_v2',C.byref(v),prev,S(C.sizeof(v)))
    return tuple(v)

def main(start,end):
    assert 1<=start<=end<=22 and sys.byteorder=='little'
    pos=array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'pos22.bin').open('rb') as f:
        pos.fromfile(f,1<<27)
    d=Device()
    try:
        p=d.alloc(4<<27)
        d.call('cuMemcpyHtoD_v2',p,P(pos.buffer_info()[0]),S(4<<27))
        lim=pos[(1<<22)-1]
        seq=d.alloc(4*lim)
        delta=d.alloc(4*lim)
        buffers=[d.alloc(24*((lim+2047)//2048)) for _ in range(2)]
        prune,invert,fees,group=[d.build(source,name) for name in ('prune','invert','fees','group')]
        d.launch(invert,(1<<19,1,1),[p,seq])
        deadline=perf_counter()+1200
        for n in range(start,end+1):
            t0=perf_counter()
            keep=masks(d,prune,p,n)
            control=n<=11
            if control:
                a=greedy((1<<n)-1)
                assert all(pos[x]==j+1 for j,x in enumerate(a[:-1]))
            target=range(1<<(n-1),1<<n) if control else keep
            bad=[];neg=0;worst=(0,None);m=None;last=[]
            for K in target:
                assert perf_counter()<deadline
                k=K.bit_count()
                limit=max((pos[unpack(K,q)] or lim+1) for q in range(k))
                length=min(pos[K],limit)
                assert 1<=length<=lim
                r=evaluate(d,fees,group,p,seq,delta,buffers,K,length)
                if control:assert r==reference(K,a,length),(K,r,reference(K,a,length))
                if K==(1<<n)-1:m=(length,r)
                if r[1]<0:
                    neg+=1
                    if worst[0]>r[1]/(1<<k):worst=r[1]/(1<<k),K
                if 2*r[1]<=-(1<<k):bad.append((K,k,r))
                if length==pos[K] and 2*r[0]<=-(1<<k):last.append((K,k,r))
            print(n,'retained',len(keep),'CPU',control,'M',m,'neg',neg,'worst',worst,
                  'lowfails',len(bad),bad[:4],'lastfails',len(last),last[:4],
                  'sec',round(perf_counter()-t0,2),flush=True)
    finally:
        d.close()

if __name__=='__main__':
    main(*map(int,sys.argv[1:]))
