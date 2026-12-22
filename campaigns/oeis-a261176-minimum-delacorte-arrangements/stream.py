from combine import *
import collections
def split(n,seed,combo):
    src=reader(n,seed)
    items=dict(src) if combo else {}
    for op in src:
        u=dict(op)
        while u:
            i=min(u);c=[]
            while i in u:
                b=u.pop(i);c.append((i,b));i=b
            items.setdefault(tuple(sorted(c)),None)
    return items
def strong(n,items,cap=1600,pilot=False):
    start=time.perf_counter()
    ops,edges,masks,vals,phi=vectors(n,items)
    if max(vals)>cap:
        return strong(n,{op:c for op,c in zip(ops,vals) if c<=cap},cap,pilot)
    size=len(vals);words=(n*n+30)//31
    print(n,'items',len(items),'active vectors',size,'min cost',min(vals),'max cost',max(vals))
    if min(vals)<0:
        i=vals.index(min(vals))
        save(n,replace(packed(n),n,ops[i]),['single',i]);return
    assert size<48000
    ctx=cu.init()
    fn=cu.Kernel((home/'strong.cu').read_text(),'strong')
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
    assert 6*cap+3*max(vals)<2**31
    prep=time.perf_counter()-t;t=time.perf_counter()
    args=[]
    for row in [data,left,ptr,mask,vals]:
        b=cu.Buffer((len(row)+1)//2);put(b,row);args.append(b)
    total=600000
    out=cu.Buffer(total*3//2);count=cu.Buffer(1);three=cu.Buffer(total)
    triples=cu.Kernel((home/'triples.cu').read_text(),'triples')
    def take(b,n):
        cu.check(cu.driver.cuMemcpyDtoH_v2(b.data,cu.U(b.address),cu.U(4*n)))
        ans=array.array('i');ans.frombytes(ct.string_at(b.data,4*n))
        return ans
    step=1024;off=0;done=0;pc=10**9;tc=10**9;tested=0
    while off<size:
        step=min(step,size-off)
        put(count,[0,0])
        fn.run(step,256,*(v.address for v in args),out.address,count.address,total,size,off,words)
        q=count.read()[0]
        if q>total:
            assert step>1
            step//=2
            continue
        if q:
            pairs=take(out,q*3)
            costs=pairs[2::3]
            v=min(costs)
            if v<pc:
                pc=v;idx=costs.index(v)
                i,j=pairs[3*idx:3*idx+2]
                h=replace(packed(n),n,ops[i]+ops[j])
                assert cost(n,h)==goals[n]+v
                if v<0:save(n,h,['pair',i,j]);return
            for u in range(0,q,8192):
                triples.run(min(8192,q-u),256,*(v.address for v in args),three.address,out.address,size,u,words)
            ans=take(three,q*2)
            costs=ans[::2]
            z=min(costs)
            if z<tc:
                idx=costs.index(z)
                i,j=pairs[3*idx:3*idx+2];k=ans[2*idx+1]
                tc=z
                h=replace(packed(n),n,ops[i]+ops[j]+ops[k])
                assert cost(n,h)==goals[n]+z
                if z<0:save(n,h,['triple',i,j,k]);return
            if pilot and (tested<2 or off+step==size):
                f=q//2
                i,j,r=pairs[3*f:3*f+3]
                e=collections.defaultdict(int)
                for b,x,y in edges[i]+edges[j]:e[2*b]+=phi[b]*x;e[2*b+1]+=phi[b]*y
                m=masks[i]|masks[j]
                opt=min(((r+vals[k]-2*sum(x*e[2*b]+y*e[2*b+1] for b,x,y in edges[k]),k)
                         for k in range(size) if not m&masks[k]),default=(10**9,-1))
                assert opt==tuple(ans[2*f:2*f+2])
                tested+=1
            done+=q
        off+=step
        if q<total//5:step=min(step*2,1024)
        if off%(8*1024)==0:print('offset',off,done,round(time.perf_counter()-t,3),flush=True)
    print(n,'bound',cap,'strong',done,'triple slots',done*size,'minimum',pc,tc,'cpu subset',tested,'sec',round(time.perf_counter()-t,3))
if __name__=='__main__':
    n=int(sys.argv[1])
    strong(n,split(n,48101,1),cap=10**8,pilot=True)
