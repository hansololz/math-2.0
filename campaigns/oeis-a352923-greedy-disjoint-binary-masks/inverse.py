"""Partial maps only, not walks. Test which dyadic constraints force the target."""
from check import fast

def immediate(x):
    y=x
    while y:
        yield x-(y&-y)
        y&=y-1


def project(n):
    N=1<<n
    M=N-1
    seq=fast(M)
    pred={y:x for x,y in zip(seq,seq[1:])}
    orig=dict(zip(seq,seq[1:]))
    g={}
    # Assign all outputs y below N. Keep the true source of every y<N/2,
    # and every true edge with both endpoints below N.
    for y in range(1,N):
        if y<N//2 or pred[y]<N:
            x=pred[y]
        else:
            # Find the least unused compatible source in a high block
            # whose immediate predecessors have already been assigned.
            x=N
            while x in g or any(i not in g for i in immediate(x)):
                x=((x|y)+1)&~y
                assert x<4*n*N
        assert x not in g and not x&y
        g[x]=y
    used=set(g.values())
    for x in range(N):
        if x in g:continue
        d=M-x
        q=0
        while g.get(q*N+d,N)<N:q+=1
        # All smaller sources with a high successor keep it.
        if x<N//2:
            y=orig[x]
        else:
            y=q*N
            lower=max(g[z] for z in immediate(x))
            while y in used or y<=lower:
                y=((y|x)+1)&~x
                if y>=(q+1)*N:
                    return None
        assert y//N==q and y not in used and y&x==0
        used.add(y)
        g[x]=y
    return g,orig


def verify(n,g,orig):
    N=1<<n
    M=N-1
    inv={y:x for x,y in g.items()}
    oi={y:x for x,y in orig.items()}
    assert len(inv)==len(g) and 0 not in inv
    assert all(inv[y]==oi[y] for y in range(1,N//2))
    assert all(orig[x]==g[x] for x in range(N//2))
    assert all(orig[x]==g[x] for x in range(N) if orig[x]<N)
    for x,y in g.items():
        assert not x&y
        assert x<N or y<N
        for z in immediate(x):
            assert g[z]<y
    for k in range(1,n+1):
        B=1<<k
        D={x for x,y in g.items() if y<B}
        assert len(D)==B-1
        for x in range(B):
            d=B-1-x
            q=0
            while q*B+d in D:q+=1
            assert q==g[x]//B
            assert (x in D)!=(d in D)
            if x<B//2:
                assert g[x]==orig[x]
        if k<n:
            assert max(inv[B-1]//B,g[B-1]//B)>=k
    return inv[M]//N,g[M]//N


def conflicts(g):
    # If x -> g[x] and g[x] -> g[g[x]], then any proper submask
    # of x must already have been used. Also look for shorter
    # compatible candidates that the claimed next two steps invert.
    cycles=[]
    for x,y in g.items():
        if y in g:
            z=g[y]
            if not x&z and z<y:cycles.append((x,y,z))
    return cycles


if __name__=='__main__':
    for n in range(2,13):
        r=project(n)
        if r is None:
            print(n,'no greedy completion of this partial map')
            continue
        g,orig=r
        print(n,'neighbours',verify(n,g,orig),'domain',len(g),'conflicts',conflicts(g)[:3])
        if n==5:print('map',sorted(g.items()))

def stability(n,g):
    """Find first failure of the two-sided greedy comparison."""
    N=1<<n
    for x in range(1,N):
        y=0
        while y<g[x]:
            if g.get(y,N)>x:
                return x,y,g[x],g.get(y)
            y=((y|x)+1)&~x
    return None


def first_diff(g,f):
    x=0
    seen=set()
    while x in g and x not in seen and g[x]==f.get(x):
        seen.add(x)
        x=g[x]
    return len(seen),x,g.get(x),f.get(x)


def rises(n,g):
    N=1<<n
    return [(x,y,g[y]) for x,y in g.items() if y in g
            and ((g[y]//N>x//N)!=(g[y]>x and x%N+y%N==N-1))]


if __name__=='__main__':
    for n in range(5,13):
        g,f=project(n)
        print('check',n,'first',first_diff(g,f),'rise errors',len(rises(n,g)),
              'comparison',stability(n,g))
