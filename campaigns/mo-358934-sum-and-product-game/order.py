from check import *

def explore(E,s,D,mode,limit=2500):
    count=Counter()
    @lru_cache(1200)
    def rec(K,i,neg,B,passed):
        count['states']+=1
        if count['states']>limit:raise OverflowError
        d=degree(K,i)
        live=frozenset(e for e in B if d[e[i]]>1)
        if not live:return 0
        if not neg and min(d.values())>1 and min(degree(K,1-i).values())>1:
            count['stable']+=1
            return -1
        opts=sorted({e[i] in neg for e in live})
        if len(opts)==1:
            order=[int(mode&1),1-int(mode&1)] if neg else [1,0]
        else:
            order=[int(t) for t in str(mode//10).zfill(4)]
        for mask in order:
            policy={v:2 if mask&(1<<k) else int(v) for k,v in enumerate(opts)}
            height=0
            for a in sorted(set(policy.values()),key=lambda a:sum(policy[e[i] in neg]==a for e in live)):
                kept=frozenset(e for e in K if (d[e[i]]>1 if a==2 else int(e[i] in neg)==a))
                actual=frozenset(e for e in live if policy[e[i] in neg]==a)
                skip=kept==K and actual==B and not neg
                if skip and passed:break
                lost=frozenset(projection(K-kept,1-i)&projection(kept,1-i))
                h=rec(kept,1-i,lost,actual,skip)
                if h<0:break
                height=max(height,h+1)
            else:return height
        return -1
    try:out=rec(E,s,D,E,False)
    except (OverflowError,RecursionError):out='budget'
    count['hits']=rec.cache_info().hits
    rec.cache_clear()
    return out,dict(count)

if __name__=='__main__':
    for j,K,i,D in layers(7):
        if j>=6:
            for m in [30211,32100,21301,10321,2310,31201,32010,1231]:
                start=perf_counter()
                h,c=explore(K,i,D,m,4500)
                print(j,m,h,c,round(perf_counter()-start,3),flush=True)
                if h!='budget':break
