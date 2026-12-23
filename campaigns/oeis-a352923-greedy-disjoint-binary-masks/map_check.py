"""Recheck partial assignments without SAT. Paths are not claimed."""
from pathlib import Path
import json
from check import greedy


def check(name):
    data=json.loads(Path(__file__).with_name(name).read_text())
    n=data['n']
    N=1<<n; M=N-1
    g=dict(data['edges'])
    inv={y:x for x,y in g.items()}
    assert len(g)==len(inv)==len(data['edges'])
    a=greedy(M)
    f=dict(zip(a,a[1:]))
    assert set(range(N))<=set(g)
    assert 0 not in inv and set(range(1,N))<=set(inv)
    h=data.get('prefix',1)
    cut=max(N//2,N-2**h) if h>=2 else N//2
    for x,y in f.items():
        if min(x,y)<cut or max(x,y)<N:assert g[x]==y
    if data.get('prefix',0) or name=='stable5t.json':
        for x,y in zip(a,a[1:]):
            if x>=N and y>=N:break
            assert g[x]==y
    for x,y in g.items():
        assert min(x,y)<N and x>=0 and y>0
        assert not (x&y) and g.get(y)!=x
        z=x
        while z:
            z=(z-1)&x
            assert g[z]<y
        for w in range(1,y):
            if not x&w:assert g[w]<=x
        if y in g:
            z=g[y]
            for i in range(n+1):
                B=1<<i
                assert (z//B>x//B)==(z>x and x%B+y%B==B-1)
    for i in range(1,n+1):
        B=1<<i
        for x in range(B):
            z=B-1-x
            assert (g[x]<B)!=(g[z]<B)
            q=0
            while g.get(q*B+z,B)<B:q+=1
            assert g[x]//B==q
    if 'T' in data:
        T=data['T']
        assert T[0]==0
        for x in range(len(T)):
            for z in range(x):
                if (z&x)==z:assert T[z]<T[x]
        for x,y in g.items():
            assert T[y]==T[x]+1
            for w in range(1,y):
                if not x&w:assert T[w]<T[x]
        if name=='stable5t.json':
            assert len(set(T))==len(T)
            for x in range(N,len(T)):
                assert (g.get(x,N)<N)==(T[x]<T[M-x%N])
            assert T[256]<T[128]
    first_power_fail=next((b for b in [1<<i for i in range(n,max(g).bit_length())]
                          if any(x>b and y<N for x,y in g.items()) and g.get(b,N)>=M),None)
    if 'cap' in data:assert first_power_fail is None
    m=inv[M]//N; p=g[M]//N
    assert max(m,p)<n
    print(name,'cut',cut,'m p',m,p,'power violation',first_power_fail,'passed')


if __name__=='__main__':
    for name in ['stable5.json','stable6.json','stable7.json','stable5o.json','stable5t.json','corner8-5.json']:
        check(name)
