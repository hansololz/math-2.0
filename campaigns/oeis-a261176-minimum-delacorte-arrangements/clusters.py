"""Search with perturbed within-family weights and exact final prime relabeling."""
from regions import *
def metadata(d,scale):
    n=d.n;N=n*n
    groups={}
    for a in range(n+1,N//2+1):
        if prime(a):groups.setdefault(N//a,[]).append(a)
    meta=[-1,0,0,0]*N;families=[]
    for m,labels in sorted(groups.items()):
        if len(labels)<2:continue
        assert m<=12
        base=len(families)//6
        for a in labels:
            energy=0
            for k in range(1,m+1):
                i=k*a-1;x,y=divmod(d.pos[i],n)
                D=U=V=0
                for l in range(1,m+1):
                    if l==k:continue
                    u,v=divmod(d.pos[l*a-1],n)
                    w=math.gcd(k,l)
                    D+=w;U+=u*w;V+=v*w
                    if l<k:energy+=w*((x-u)**2+(y-v)**2)
                assert meta[4*i]<0
                meta[4*i:4*i+4]=[len(families)//6,D,U,V]
            families.extend([a,base,len(labels),energy,m,labels[-1]-labels[0]])
    d.setup(meta,families,scale)
    return groups

def sample(d,choices,ans,j):
    n=d.n
    alt=recover(d.g,n,choices[64*j:64*j+64],ans[68*j:68*j+68])
    h,gain=canonical(n,alt)
    x=cost(n,h)-goals[n]
    assert x==ans[68*j+64],(n,j,x,ans[68*j+64],gain)
    return h

def run(seed,orders,rounds,steps,kinds,scale,count=8192,pilot=False):
    d=Device(count,True)
    start=time.perf_counter()
    for n in orders:
        rng=random.Random(seed+n)
        g=packed(n)
        d.load(n,g)
        assert cost(n,g)==goals[n] and canonical(n,g)[1]==0
        groups=metadata(d,scale)
        vals=[];check=0
        for r in range(rounds):
            for kind in kinds:
                choices=selections(d,count,rng,kind)
                salt=rng.randrange(2**32)
                ans=d.run(choices,steps,salt)
                t=ans[64::68]
                if min(t)<0:
                    j=t.index(min(t))
                    best=sample(d,choices,ans,j)
                    save(n,best,[seed,orders,rounds,steps,kinds,scale,count,r,kind,salt,j])
                    return
                vals.extend(t)
                if pilot:
                    ids=[0,1,2,3,t.index(max(t)),t.index(min(t)),count-1]
                elif r==0 and kind==kinds[0]:ids=[0]
                else:ids=[]
                for j in ids:sample(d,choices,ans,j);check+=1
        print(n,len(vals),'zeros',vals.count(0),'minpos',min((x for x in vals if x>0),default=None),
              'verified',check,'elapsed',round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:run(731,[18,23],1,128,[0,3],-25,1024,True)
    else:
        seed,orders,rounds,steps,kinds,scale=sys.argv[1:]
        run(int(seed),list(map(int,orders.split(','))),int(rounds),int(steps),list(map(int,kinds)),int(scale))
