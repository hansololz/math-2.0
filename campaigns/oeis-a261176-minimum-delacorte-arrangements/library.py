"""Collect low-cost reassignments, joining their displacement vectors on disjoint supports."""
from clusters import *


def rowop(g,d,choices,ans,j):
    move=ans[j*68:j*68+64]
    use=choices[j*64:j*64+64]
    return tuple(sorted((i,use[move[t]]) for t,i in enumerate(use) if move[t]!=t))

def replace(g,n,moves):
    p=inverse(n,g)
    h=g.copy()
    for i,j in moves:h[p[j]]=i+1
    inverse(n,h)
    return h

def labelop(n,g,h):
    return tuple(sorted((v-1,w-1) for w,v in zip(g,h) if v!=w))

def saver(n,entries,stamp):
    name=cache/f'del{n}ops{stamp}.json'
    name.write_text(json.dumps([(v,k)for k,v in entries.items()],separators=(',',':')))

def reader(n,stamp):
    return {tuple(map(tuple,k)):v for v,k in json.loads((cache/f'del{n}ops{stamp}.json').read_text())}

def collect(n,seed,rounds,kindset,scale=-21,steps=512,threshold=1600):
    d=Device(8192,True);g=packed(n);d.load(n,g)
    groups=metadata(d,scale)
    t0=time.perf_counter()
    rng=random.Random(seed+n)
    known={};entries={};seen=set()
    for r in range(rounds):
        for kind in kindset:
            choices=selections(d,8192,rng,kind)
            ans=d.run(choices,steps,rng.randrange(2**32))
            for j,c in enumerate(ans[64::68]):
                if c>threshold:continue
                if c<0:
                    save(n,sample(d,choices,ans,j),[n,seed,r,kind,j])
                    return
                if c==0:continue
                raw=rowop(g,d,choices,ans,j)
                sig=tuple((i,k)for i,k in raw if d.infoP[5*i+2]>0)
                if sig in seen:continue
                seen.add(sig)
                # Inactive labels (1 and primes > n*n/2) have identical rows.
                # Remove any cycle solely on inactive labels.
                u=dict(raw);op=[]
                for i in list(u):
                    if i not in u:continue
                    cycle=[]
                    while i in u:
                        a=u.pop(i);cycle.append((i,a));i=a
                    if any(d.infoP[5*b+2] for b,_ in cycle):op.extend(cycle)
                locked=tuple(sorted(op))
                h,gain=canonical(n,replace(g,n,locked))
                if gain:entries[locked]=c+gain
                entries[labelop(n,g,h)]=c
                if len(seen)<3:assert cost(n,h)-goals[n]==c
        print('round',r+1,n,'unique',len(entries),'distinct energies',len(set(entries.values())),'elapsed',round(time.perf_counter()-t0,2),flush=True)
    saver(n,entries,seed)
    return entries

if __name__=='__main__':
    collect(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),list(map(int,sys.argv[4])))
