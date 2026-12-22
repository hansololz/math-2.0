from swaps import *
from collections import Counter

def prime(a):
    return a>=2 and all(a%p for p in range(2,1+math.isqrt(a)))

def canonical(n,g):
    """At fixed positions of k*p for each k, permute the primes of equal multiplicity."""
    p=inverse(n,g)
    N=n*n
    groups={}
    for a in range(n+1,N+1):
        if prime(a):groups.setdefault(N//a,[]).append(a)
    q=p.copy();gain=0
    for m,labels in groups.items():
        def value(a):
            cells=[divmod(p[i*a-1],n) for i in range(1,m+1)]
            return sum(math.gcd(i+1,j+1)*((x-u)**2+(y-v)**2)
                     for i,(x,y) in enumerate(cells) for j,(u,v) in enumerate(cells[:i]))
        rows=[(value(a),a) for a in labels]
        gain+=sum(c*a for c,a in rows)
        for b,(c,a) in zip(labels,sorted(rows,key=lambda x:-x[0])):
            gain-=c*b
            for i in range(1,m+1):q[b*i-1]=p[a*i-1]
    return grid(n,q),gain

def oldtest():
    rng=random.Random(61222)
    d=Device(8192)
    for n in [20,23]:
        g=archive(n)[1];d.load(n,g)
        baseline=cost(n,g);cg,gain=canonical(n,g)
        print(n,'canonical',gain,baseline-goals[n],cost(n,cg)-goals[n])
        assert cost(n,cg)+gain==baseline
        assert canonical(n,packed(n))[1]==0
        pivots=[v for v,b in enumerate(g) if b!=packed(n)[v] and d.infoP[5*(b-1)+2]]
        options=[]
        for x in pivots:
            def distance(y):return (y//n-x//n)**2+(y%n-x%n)**2
            options.append([g[t]-1 for t in sorted(range(n*n),key=distance)[:64]])
        choices=array.array('i')
        for i in range(8192):
            label=options[i%len(options)]
            j=rng.randrange(1,64);label[1],label[j]=label[j],label[1]
            choices.extend(label)
        for steps in [160,960,3200]:
            start=time.perf_counter()
            o=d.run(choices,steps,19010+n+steps)
            t=time.perf_counter()-start
            print(steps,'s',round(t,3),'most common',Counter(o[64::68]).most_common(3),'lowest',min(o[64::68]),'negative',sum(x<0 for x in o[64::68]))
            j=o[64::68].index(min(o[64::68]))
            best=recover(g,n,choices[64*j:64*j+64],o[68*j:68*j+68])
            assert cost(n,best)-baseline==o[68*j+64]
if __name__=='__main__':oldtest()
