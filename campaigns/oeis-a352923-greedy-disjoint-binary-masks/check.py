"""Exact sequential prefix checks of A109812 and A352923. Python standard library only."""
from collections import Counter

def fast(mask):
    used={0}
    f={}
    x=0
    out=[x]
    while len(out)<2 or out[-2]!=mask:
        # Proper submasks precede x since any choice of x was also
        # compatible with them. Their successors are strictly smaller:
        # f(x) is compatible and still unused when each submask speaks.
        t=x
        v=0
        while t:
            v=max(v,f[x^(t&-t)])
            t&=t-1
        v=((v|x)+1)&~x
        while v in used:v=((v|x)+1)&~x
        f[x]=v
        used.add(v)
        x=v
        out.append(x)
    return out

def greedy(mask):
    used = {0}
    last = 0
    out = [last]
    while len(out) < 2 or out[-2] != mask:
        # Enumerate nonnegative masks disjoint from last, in increasing order.
        # (v | last)+1 carries across all forbidden bits directly to the
        # lowest available zero. Clear forbidden bits after the carry.
        v = 0
        while v in used:
            v = ((v | last)+1) & ~last
        used.add(v)
        out.append(v)
        last = v
    return out

def control(n):
    out=[0]
    for _ in range(n):
        v=1
        while v in out or v & out[-1]:
            v+=1
        out.append(v)
    return out

published=[0,1,2,4,4,6,7,8,9,10,11,12,14,14,16,18,18,18,20]
def inspect(a,n):
    N=1<<n
    M=N-1
    pos={v:i for i,v in enumerate(a)}
    assert pos[M]+1<len(a) and all(pos[i]<=pos[M] for i in range(N))
    m,r=a[pos[M]-1]//N,a[pos[M]+1]//N
    assert max(m,r)==published[n]
    ib=[0]*N
    g=[0]*N
    T,H,I,E,channels=(Counter() for _ in range(5))
    for j,y in enumerate(a[:pos[M]+1]):
        q,x=divmod(y,N)
        if j<pos[M-x]:
            I[q]+=1
            g[x]+=1
            if j and a[j-1]>=N:
                H[q]+=1
                channels[(a[j-1]//N,q)]+=1
            if j: assert a[j+1]<N
            if not j: H[q]+=1
    for x in range(N):
        y=a[pos[M-x]+1]
        b,d=divmod(y,N)
        ib[x]=b
        assert d&x==d
        assert all(pos[i*N+x]<pos[M-x] for i in range(b))
        assert pos.get(b*N+x,len(a))>pos[M-x]
        if x==d:
            T[b]+=1
            if x:assert a[pos[M-x]+2]//N==((b+1)&(-b-1))
    B=[sum(u>=q for u in ib) for q in range(max(r,max(I))+2)]
    assert sum(I.values())==M
    for q in range(len(B)-1):
        E[q]=I[q]-B[q+1]
        assert E[q]>=0 and B[q]==2*B[q+1]+T[q]-H[q]+E[q]
    return pos[M],m,r,B,T,H,I,E,channels,ib

if __name__=='__main__':
    a=fast(65535)
    first=greedy(4095)
    assert first==a[:len(first)]
    assert a[:257]==control(256)
    print('literal control through 256')
    for n in range(1,17):
        end,m,r,B,T,H,I,E,channels,ib=inspect(a,n)
        print(n,end,m,r,'B',B[:-1])
        if n in (16,):
            for name,c in [('exact',T),('high',H),('extra',E)]:
                print(name,[c[q] for q in range(len(B)-1)])
            print('incoming',sorted(channels.items())[:18])
