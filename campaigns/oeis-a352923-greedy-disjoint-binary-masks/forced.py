"""Minimum forced potential over all inclusion-closed sets of low sources.
Find an integral flow. Independently check the capacities, conservation and
capacity of the proposed minimizing ideal without using the max flow code.
"""
from check import fast
import sys
from collections import deque
from time import perf_counter


def submasks(x):
    t=x
    while True:
        yield t
        if not t:return
        t=(t-1)&x


def down(x):
    t=x
    while t:
        yield x-(t&-t)
        t&=t-1


def build(n,mode):
    N=1<<n; M=N-1
    a=fast(M);f=dict(zip(a,a[1:]));pos={x:i for i,x in enumerate(a)}
    k=N+1
    base=[0]*N
    for d in range(N):
        base[d]=k
        k+=f[M-d]//N
    edges=[]
    def link(u,v,cap=N+1):
        edges.append((u,v,cap))
    def gate(d,q):
        assert 0<=q<f[M-d]//N
        return base[d]+q
    for x in range(N):
        link(N,x,1)
        for z in down(x):link(x,z)
        d=M-x
        q,y=divmod(f[x],N)
        for i in range(q):
            u=gate(d,i)
            link(u,x,1<<i)
            if i:link(u,u-1)
            for z in down(d):link(u,gate(z,i))
        if x==M:continue
        if mode>=1 and pos[x]<pos[M-x]:link(x,gate(x,0))
        if mode<2:
            if q:link(x,gate(y,q-1))
            for z in down(y):link(x,gate(z,q))
        elif mode==2:
            if q:link(x,gate(d,q-1))
            # Maximal submasks of d strictly below y.
            for bit in down(y):
                h=y-bit
                z=(y&(-2*h))|(d&(h-1))
                assert z<y and z&d==z
                link(x,gate(z,q))
        elif mode==3:
            if y<d:link(x,gate(y,q))
            else:
                for z in down(y):link(x,gate(z,q))
        else:raise ValueError(mode)
    return k,edges,f,pos


def dinic(k,edges,src,sink):
    adj=[[] for _ in range(k)]
    out=[]; cap=[]
    for u,v,c in edges:
        adj[u].append(len(out));adj[v].append(len(out)+1)
        out.extend([v,u]);cap.extend([c,0])
    ans=0
    while True:
        h=[-1]*k;h[src]=0;todo=deque([src])
        while todo:
            u=todo.popleft()
            for i in adj[u]:
                v=out[i]
                if cap[i] and h[v]<0:h[v]=h[u]+1;todo.append(v)
        if h[sink]<0:
            return ans,[i for i in range(src) if h[i]>=0],cap[1::2]
        cur=[0]*k
        def send(u,p):
            if u==sink:return p
            while cur[u]<len(adj[u]):
                i=adj[u][cur[u]];v=out[i]
                if cap[i] and h[v]==h[u]+1:
                    z=send(v,min(p,cap[i]))
                    if z:
                        cap[i]-=z;cap[i^1]+=z
                        return z
                cur[u]+=1
            return 0
        while True:
            a=send(src,src)
            if a==0:break
            ans+=a


def literal(n,mode,f,pos,ideal):
    N=1<<n;M=N-1
    assert M not in ideal
    e=[0]*N
    for x in ideal:
        d=M-x;q,y=divmod(f[x],N)
        assert all(v in ideal for v in down(x))
        if mode>=1 and pos[x]<pos[M-x]:e[x]=max(e[x],1)
        for z in submasks(d if mode==2 else y):
            h=q+int(z<y or mode==3 and z<d)
            e[z]=max(e[z],h)
    return sum(1<<e[M-x] for x in range(N) if x not in ideal)


def verify(k,edges,N,answer,flow):
    assert len(edges)==len(flow)
    b=[0]*k
    for (u,v,c),z in zip(edges,flow):
        assert 0<=z<=c
        b[u]-=z;b[v]+=z
    assert b[N]==-answer and b[N-1]==answer
    b[N]=b[N-1]=0
    assert not any(b)


def run(n,mode):
    N=1<<n; t0=perf_counter()
    k,edges,f,pos=build(n,mode)
    answer,sol,flow=dinic(k,edges,N,N-1)
    verify(k,edges,N,answer,flow)
    assert literal(n,mode,f,pos,set(sol))==answer
    active=[N-1-i for i in range(N) if i not in set(sol)] if n<=10 else []
    if n<=3:
        candidates=[{x for x in range(N) if b>>x&1} for b in range(1<<(N-1))]
        assert answer==min(literal(n,mode,f,pos,c) for c in candidates
                           if all(set(down(x))<=c for x in c))
    print('mode',mode,'n',n,'min',answer,'half',N//2,'active',N-len(sol),
          active[:12],'time',round(perf_counter()-t0,2),flush=True)


if __name__=='__main__':
    end=int(sys.argv[1])
    assert 1<=end<=15
    for mode in map(int,sys.argv[2:]):
        for n in range(1,end+1):run(n,mode)
