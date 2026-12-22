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
    assert 4*cap+2*max(vals)<2**31
    prep=time.perf_counter()-t;t=time.perf_counter()
    args=[]
    for row in [data,left,ptr,mask,vals]:
        b=cu.Buffer((len(row)+1)//2);put(b,row);args.append(b)
    total=1000000
    out=cu.Buffer(total*3//2);count=cu.Buffer(1);put(count,[0,0])
    for off in range(0,size,2048):
        fn.run(min(2048,size-off),256,*(v.address for v in args),out.address,count.address,total,size,off,words)
    q=count.read()[0]
    assert q<=total,q
    cu.check(cu.driver.cuMemcpyDtoH_v2(out.data,cu.U(out.address),cu.U(12*q)))
    result=array.array('i');result.frombytes(ct.string_at(out.data,12*q))
    print('strong',q,'gpu',round(time.perf_counter()-t,4),'sec','minimum pair',min(result[2::3],default=None))
    a=sorted(zip(result[::3],result[1::3],result[2::3]))
    for i,j,v in a[:3]:
        assert cost(n,replace(packed(n),n,ops[i]+ops[j]))-goals[n]==v
    if pilot:
        sample=set(range(min(256,size)))|{size//2,size//3,size-1}
        exact=[]
        for i in sorted(sample):
            e={b:(x*phi[b],y*phi[b])for b,x,y in edges[i]}
            for j in range(i):
                if masks[i]&masks[j]:continue
                z=sum(x*e[b][0]+y*e[b][1] for b,x,y in edges[j] if b in e)
                if 4*z>vals[i]+vals[j]:exact.append((i,j,vals[i]+vals[j]-2*z))
        assert [v for v in a if v[0] in sample]==exact
        print('control',len(sample),len(exact))
    if not a:return
    if min(result[2::3])<0:
        i,j,v=min(a,key=lambda z:z[2])
        save(n,replace(packed(n),n,ops[i]+ops[j]),['double',i,j]);return
    triples=cu.Kernel((home/'triples.cu').read_text(),'triples')
    start=time.perf_counter()
    put(out,itertools.chain.from_iterable(a))
    three=cu.Buffer(q)
    for off in range(0,q,2048):
        triples.run(min(2048,q-off),256,*(v.address for v in args),three.address,out.address,size,off,words)
    three.read()
    ans=array.array('i');ans.frombytes(ct.string_at(three.data,q*8))
    z=min(ans[::2]);idx=ans[::2].index(z);i,j,_=a[idx];k=ans[2*idx+1]
    print('n',n,'remaining triple slots',q*size,'min',z,'gpu',round(time.perf_counter()-start,4))
    if z<10**9:
        h=replace(packed(n),n,ops[i]+ops[j]+ops[k])
        assert cost(n,h)==goals[n]+z
        if z<0:save(n,h,['triple',i,j,k]);return
    if pilot:
        for f in {0,2,q//3,q-1,idx}:
            if f>=q:continue
            i,j,r=a[f]
            e=collections.defaultdict(int)
            for b,x,y in edges[i]+edges[j]:e[2*b]+=phi[b]*x;e[2*b+1]+=phi[b]*y
            mask=masks[i]|masks[j]
            op=min(((r+vals[k]-2*sum(x*e[2*b]+y*e[2*b+1] for b,x,y in edges[k]) ,k)
                    for k in range(size) if not mask&masks[k]),default=(10**9,-1))
            assert op==tuple(ans[2*f:2*f+2]),(op,f)
        print('triple controls passed')
if __name__=='__main__':
    n,combo,pilot,cap=map(int,sys.argv[1:])
    strong(n,split(n,48101,combo),cap,pilot)
