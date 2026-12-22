"""Sweep region and arithmetic neighborhoods, with CPU verification."""
from trial import *
import itertools

def selections(d,count,rng,kind):
    n=d.n;g=d.g;N=n*n
    active=[i for i in range(N) if d.infoP[5*i+2]]
    X,Y=zip(*(divmod(v,n) for v in d.pos))
    def dist(i,j):return (X[i]-X[j])**2+(Y[i]-Y[j])**2
    options=[]
    for _ in range(128):
        a=rng.choice(active)
        if kind==0: # elliptic regions, sometimes eccentric
            k=rng.choice([1,2,3,6]);l=rng.choice([1,2,4,8]);s=rng.choice([-1,1,0,0])
            def key(i):return k*(X[i]-X[a]+s*(Y[i]-Y[a]))**2+l*(Y[i]-Y[a])**2
        elif kind==1:
            b=rng.choice(active)
            while dist(a,b)<6:b=rng.choice(active)
            def key(i):return min(dist(i,a),dist(i,b))
        elif kind==2:
            div=rng.randrange(5,n+14)
            seeds=[i for i in range(div-1,N,div)]
            while len(seeds)>40:seeds=rng.sample(seeds,40)
            def key(i):return min(dist(i,j) for j in seeds)
        elif kind==3:
            k=rng.randrange(2,18)
            div=[a for a in range(n+1,N+1) if prime(a) and 1<N//a<=k+3]
            a=rng.choice(div)
            seeds=[i for i in range(a-1,N,a)]
            def key(i):return min(dist(i,j) for j in seeds)
        elif kind==4:
            # Spread out along a band around a selected radius
            x=rng.randrange(n)-n//2;y=rng.randrange(n)-n//2
            def radial(i):return (2*X[i]-n+1+x)**2+(2*Y[i]-n+1+y)**2
            target=radial(a)
            def key(i):return abs(radial(i)-target)
        else:
            def key(i):return dist(i,a)
        length=rng.choice([64,64,64,72,92])
        selected=sorted(range(N),key=key)[:length]
        labels=selected if length==64 else rng.sample(selected,64)
        if not any(d.infoP[5*j+2] for j in labels):raise ValueError()
        options.append(labels)
    choices=array.array('i')
    for i in range(count):
        labels=options[i%len(options)]
        j=rng.randrange(64)
        while not d.infoP[5*labels[j]+2]:j=rng.randrange(64)
        labels[0],labels[j]=labels[j],labels[0]
        j=rng.randrange(1,64);labels[1],labels[j]=labels[j],labels[1]
        choices.extend(labels)
    return choices

def save(n,g,comment):
    value=cost(n,g)
    out=dict(n=n,score=value,grid=g,comment=comment)
    path=home/('witness-%d-%d.json'%(n,value))
    path.write_text(json.dumps(out,indent=1))
    print('STRICT IMPROVEMENT',n,value,comment,flush=True)

def batch(seed,orders,rounds,steps,kindset,count=8192,mode=-1):
    d=Device(count)
    t0=time.perf_counter()
    for n in orders:
        g=packed(n);d.load(n,g)
        assert cost(n,g)==goals[n]
        rng=random.Random(n*451+seed);salt0=seed+n*65536
        for kind in kindset:
            t=0;minpos=10**9;zero=0
            for r in range(rounds):
                choices=selections(d,count,rng,kind)
                start=time.perf_counter()
                salt=salt0+(r+kind*1000)*count
                ans=d.run(choices,steps,salt,mode)
                t+=time.perf_counter()-start
                scores=ans[64::68]
                zero+=scores.count(0)
                minpos=min(minpos,min((x for x in scores if x>0),default=10**9))
                if min(scores)<0 or r==0:
                    j=scores.index(min(scores)) if min(scores)<0 else rng.randrange(count)
                    alt=recover(g,n,choices[64*j:64*j+64],ans[68*j:68*j+68])
                    assert cost(n,alt)-goals[n]==scores[j]
                    if scores[j]<0:
                        save(n,alt,[seed,salt,steps,r,kind,j,mode])
                        return
            print(n,'family',kind,'trials',rounds*count,'zero',zero,'minpositive',minpos,'gpu',round(t,2),'elapsed',round(time.perf_counter()-t0,2),flush=True)
if __name__=='__main__':
    args=sys.argv[1:]
    batch(int(args[0]),[int(s) for s in args[1].split(',')],int(args[2]),int(args[3]),[int(s) for s in args[4]],mode=int(args[5]) if len(args)>5 else -1)
