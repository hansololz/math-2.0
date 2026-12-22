from library import *
def vectors(n,items):
    g=packed(n);p=inverse(n,g);N=n*n
    X,Y=zip(*(divmod(v,n) for v in p))
    D=N//2;phi=list(range(D+1))
    for a in range(2,D+1):
        if phi[a]==a:
            for t in range(a,D+1,a):phi[t]-=phi[t]//a
    divisors=[[]for _ in range(N)]
    sums=[]
    for a in range(D+1):
        u=v=0
        if a>=2:
            for i in range(a-1,N,a):
                divisors[i].append(a);u+=X[i];v+=Y[i]
        sums.append((u,v))
    seen={};ops=[];edges=[];masks=[];vals=[]
    for op,score in items.items():
        m=0;d={}
        for i,j in op:
            m|=1<<i
            x=X[j]-X[i];y=Y[j]-Y[i];z=x*(X[i]+X[j])+y*(Y[i]+Y[j])
            for b in divisors[i]:
                s,t,r=d.get(b,(0,0,0))
                d[b]=s+x,t+y,r+z
        check=sum(phi[b]*((N//b)*r-x*(2*sums[b][0]+x)-y*(2*sums[b][1]+y)) for b,(x,y,r) in d.items())
        if score is None:score=check
        assert check==score,(score,check)
        e=tuple(sorted((b,x,y) for b,(x,y,r) in d.items() if x or y))
        if not e:continue
        # A prior move with no greater cost and smaller support dominates this one.
        if any((s&m)==s and c<=score for s,c in seen.get(e,[])):continue
        seen.setdefault(e,[]).append((m,score))
        edges.append(e);ops.append(op);vals.append(score);masks.append(m)
    return ops,edges,masks,vals,phi

def cpumin(i,edges,masks,vals,phi):
    e={b:(x*phi[b],y*phi[b])for b,x,y in edges[i]}
    return min(((vals[i]+vals[j]-2*sum(x*e[b][0]+y*e[b][1] for b,x,y in edges[j] if b in e),j)
                 for j in range(i) if not masks[i]&masks[j]),default=(10**9,-1))

def combine(n,seed,bound,pilot=False):
    items=reader(n,seed)
    items={k:v for k,v in items.items() if v<=bound}
    start=time.perf_counter()
    ops,edges,masks,vals,phi=vectors(n,items)
    size=len(vals);words=(n*n+30)//31
    print('checked',len(items),'kept',size,'sec',round(time.perf_counter()-start,3))
    assert 0<size<50000
    t=time.perf_counter()
    ctx=cu.init()
    fn=cu.Kernel((home/'joins.cu').read_text(),'joins')
    t=time.perf_counter()
    data=array.array('i',[0])*(2*size*len(phi));left=array.array('i');ptr=[0]
    mask=array.array('i',[0])*(size*words)
    for i,row in enumerate(edges):
        for b,x,y in row:
            left.extend((b,x*phi[b],y*phi[b]))
            data[b*2*size+i]=x;data[(b*2+1)*size+i]=y
        ptr.append(len(left)//3)
        for w in range(words):mask[w*size+i]=(masks[i]>>(31*w))&0x7fffffff
    # Integer product bound by Cauchy-Schwarz for weighted vectors.
    cap=max(sum(phi[b]*(x*x+y*y) for b,x,y in row) for row in edges)
    assert 2*cap+2*max(vals)<2**31
    prep=time.perf_counter()-t;t=time.perf_counter()
    args=[]
    for row in [data,left,ptr,mask,vals]:
        b=cu.Buffer((len(row)+1)//2);put(b,row);args.append(b)
    out=cu.Buffer(size)
    for off in range(0,size,2048):
        fn.run(min(2048,size-off),256,*(v.address for v in args),out.address,size,off,words)
    out.read()
    val=array.array('i');val.frombytes(ct.string_at(out.data,8*size))
    gpu=time.perf_counter()-t;t=time.perf_counter()
    ids=list(range(min(180,size))) if pilot else [0,1,9]
    ids.extend([size//3,size//2,size-1])
    for i in ids:assert cpumin(i,edges,masks,vals,phi)==tuple(val[2*i:2*i+2])
    print('cap',cap,'prep',round(prep,3),'gpu',round(gpu,4),'cpu rows',len(ids),round(time.perf_counter()-t,3))
    best=sorted((v,i,j)for i,(v,j)in enumerate(zip(val[::2],val[1::2]))if j>=0)
    print(n,'pair slots',size*(size-1)//2,'minimum',best[0][0],'better than each',
          sum(v<min(vals[i],vals[j])for v,i,j in best),'best residual for later',min(v-vals[i] for v,i,j in best))
    for v,i,j in best[:2]:
        h=replace(packed(n),n,ops[i]+ops[j])
        assert cost(n,h)==goals[n]+v
        if v<0:save(n,h,[n,seed,bound,i,j]);return
    return best,ops,vals
if __name__=='__main__':combine(*(int(x)for x in sys.argv[1:]))
