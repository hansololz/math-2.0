from math import gcd
from collections import Counter
def orbit(x,y,n):
    seen={}
    gs=[]
    for i in range(n+1):
        if (x,y) in seen:
            return seen[x,y],i-seen[x,y],max(map(max,seen)),gs
        seen[x,y]=i
        g=gcd(x,y)
        gs.append(g)
        x,y=y,g+(x+y)//g
    return None,None,max(map(max,seen)),gs[:-1]
if __name__=="__main__":
    assert orbit(1,2,3200)[:3]==(277,2901,2269429312765395470820)
    assert orbit(52,378,20)[:2]==(6,12)
    for odd in [True,False]:
        stats=Counter()
        lengths=[]
        freq=Counter()
        longest=(0,)
        for x in range(1,51):
            for y in range(1,51):
                if bool(x*y%2)!=odd: continue
                t,p,m,gs=orbit(x,y,1000 if odd else 10000)
                stats[p]+=1
                lengths.append(m.bit_length())
                freq.update(gs)
                run=0
                for i,g in enumerate(gs):
                    run=run+1 if g==3 else 0
                    longest=max(longest,(run,x,y,i))
        print(odd,stats,min(lengths),max(lengths),freq.most_common(10),longest,flush=True)
