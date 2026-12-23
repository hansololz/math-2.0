"""Check the potential immediately after nonterminal exact low departures.
Use pos22.bin and the CUDA interfaces from cuts.py. Ignore jumps after
the empty column has reached the sufficient threshold. The exact departures
with exponent >= k automatically have that property.
"""
from cuts import (array, Path, C, sys, perf_counter, greedy, unpack, Device,
                  U, P, S, kernels, evaluate, masks)

INF = 1 << 58
source = kernels.replace('delta[b-1]=-(1<<h);',r'''
    // Positive ordinal and exact inside component, exempt terminal visit.
    int flag=d && h<k && p[d+outside(K,h)]==b+1 ? 1<<25 : 0;
    delta[b-1]=-(1<<h)-flag;''').replace(
    'return {a.net+b.net,min(a.low,a.net+b.low),min(a.all,a.net+b.all)};',r'''
    // low = first selected value, all = minimum excluding first
    L first=a.low, rest=a.all;
    if(b.low!=inf){
        if(first==inf)first=a.net+b.low;
        else rest=min(rest,a.net+b.low);
    }
    if(b.all!=inf)rest=min(rest,a.net+b.all);
    return {a.net+b.net,first,rest};'''.replace('    // low', '    const L inf=1ll<<58;\n    // low')).replace(
    'r.all=min(r.all,r.net);','').replace(
    'if(v<0)r.low=min(r.low,r.net);',r'''
                if(v<-(1<<25)){
                    v+=1<<25;
                    if(r.low==inf)r.low=r.net+v;
                    else r.all=min(r.all,r.net+v);
                }''')


def control(K, seq, report=False):
    seen=set()
    h={}
    hits=[]
    k=K.bit_count()
    net=0
    for x,y in zip(seq,seq[1:]):
        d=x&K
        if x==d:
            v=h.get(K-x,0)
            net-=1<<v
            if x!=K and 0<v<k and y&K==K-x:
                if report and net<0:print('negative',K,x,y,v,len(hits),net)
                hits.append(net)
        seen.add(x)
        if K-d not in seen:
            j=h.get(d,0)
            net-=1<<j
            while j<k and d+unpack(K,j) in seen:j+=1
            h[d]=j
            net+=1<<j
        if x==K:
            return net,hits[0] if hits else INF,min(hits[1:],default=INF)
    raise ValueError('short input')


def main(stop):
    assert 1<=stop<=22 and sys.byteorder=='little'
    pos=array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'pos22.bin').open('rb') as f:
        pos.fromfile(f,1<<27)
    d=Device()
    deadline=perf_counter()+1200
    try:
        p=d.alloc(4<<27)
        d.call('cuMemcpyHtoD_v2',p,P(pos.buffer_info()[0]),S(4<<27))
        lim=pos[(1<<stop)-1]
        delta=d.alloc(4*lim)
        bufs=[d.alloc(24*((lim+2047)//2048)) for _ in range(2)]
        prune,create,group=[d.build(source,name) for name in ('prune','events','group')]
        for n in range(1,stop+1):
            checks=n<=11
            keep=masks(d,prune,p,n)
            if checks:
                seq=greedy((1<<n)-1)
                assert all(pos[x]==i+1 for i,x in enumerate(seq[:-1]))
            early=[];late=[];examples=0
            target=range(1<<(n-1),1<<n) if checks else keep
            for K in target:
                assert perf_counter()<deadline
                r=evaluate(d,create,group,p,delta,bufs,K,pos)
                assert r[0]==-(1<<K.bit_count())
                if checks:
                    c=control(K,seq)
                    assert c==r,(K,c,r)
                    if K not in keep:assert min(r[1:])>=0
                examples+=int(r[2]!=INF)
                if r[1]<0:early.append((K,r[1]))
                if r[2]<0:late.append((K,r[2]))
            print(n,'tested',len(target),'two+',examples,'negative first',len(early),early[:3],
                  'later',len(late),late[:4],flush=True)
            if late and checks:
                for K,_ in late[:2]:control(K,seq,True)
    finally:
        d.close()


if __name__=='__main__':
    main(int(sys.argv[1]))
