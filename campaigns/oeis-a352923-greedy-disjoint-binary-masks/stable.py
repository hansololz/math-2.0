"""Finite relaxation of A352923 on all edges with a low endpoint.

Project Python: stable.py n [row-cap] [order flag] [target flag] [save]
order=0 imposes two-sided comparison. order=1 also asks for times (ties
possible). order=2 requires distinct times and the full true prefix up to
the first high-high transition, with strict complementary cuts.
order=3 adds power-of-two precedence and a contiguous finite range.
target=0 requests both-small, 1 requests p small, 2 pins to actual path.
"""
import sys
from collections import defaultdict
import json
from pathlib import Path
from inverse import immediate, verify, first_diff, rises, stability, fast
from z3 import Bool,Int,Or,Implies,Not,AtMost,Solver,sat,is_true,Distinct


def compat(x,lim):
    y=0
    while y<lim:
        yield y
        y=((y|x)+1)&~x


def search(n,cap,order=0,target=0,save=''):
    N=1<<n
    M=N-1
    end=(cap+1)*N
    seq=fast(M)
    f=dict(zip(seq,seq[1:]))
    inv={y:x for x,y in f.items()}
    edges={}
    source=defaultdict(dict)
    output=defaultdict(list)
    S=Solver()
    S.set(timeout=45000)
    for x in range(end):
        if x<N:
            if x<N//2 or f[x]<N:
                outputs=[f[x]]
            else:
                high=n*N if target!=2 else end
                outputs=[y for y in compat(x,high) if y>=N]
        elif x in f and f[x]<N//2:
            outputs=[f[x]]
        else:
            outputs=[y for y in compat(x,N) if y>=N//2 and inv[y]>=N
                     and (y<M or target!=0 or x<n*N)]
        if target==2:outputs=[y for y in outputs if f.get(x)==y]
        for y in outputs:
            if y>=end:continue
            e=Bool('e%d_%d'%(x,y))
            source[x][y]=edges[x,y]=e
            output[y].append(e)
    for x in range(end):
        if len(source[x])>1:S.add(AtMost(*source[x].values(),1))
        if len(output[x])>1:S.add(AtMost(*output[x],1))
        if x<N:S.add(Or(*source[x].values()))
        if 0<x<N:S.add(Or(*output[x]))
    cache={}
    def le(z,u):
        if (z,u) not in cache:
            vs=[e for w,e in source[z].items() if w<=u]
            cache[z,u]=Or(*vs)
        return cache[z,u]
    T=[Int('t%d'%i) for i in range(end)] if order else []
    if order:
        S.add(T[0]==0)
        for x in range(1,end):
            for z in immediate(x):S.add(T[z]<T[x])
    if order>=2:
        S.add(Distinct(*T))
        for x in range(N,end):
            S.add(le(x,M)==(T[x]<T[M-x%N]))
        for x,y in zip(seq,seq[1:]):
            if min(x,y)>=N:break
            S.add(edges.get((x,y),False))
    if order>=3:
        for x in range(1,end):
            S.add(T[x]<end)
            if not x&(x-1) and x>=2:S.add(T[x//2]<T[x])
    for (x,y),e in edges.items():
        for z in immediate(x):
            S.add(Implies(e,le(z,y-1)))
        for z in compat(x,y):
            if z:
                S.add(Implies(e,le(z,x)))
                if order:S.add(Implies(e,T[z]<T[x]))
        if x<N:
            a=y//N*N+M-x
            S.add(Implies(e,Not(le(a,M))))
        if order:
            S.add(Implies(e,T[y]==T[x]+1))
        elif (y,x) in edges:
            S.add(Implies(e,Not(edges[y,x])))
    r=S.check()
    print(n,cap,order,target,len(edges),r,flush=True)
    if r!=sat:return
    m=S.model()
    g={x:y for (x,y),e in edges.items() if is_true(m[e])}
    print('neighbours',verify(n,g,f),'comparison',stability(n,g),
          'first',first_diff(g,f),'rises',len(rises(n,g)),flush=True)
    assert stability(n,g) is None and not rises(n,g)
    if save:
        data={'n':n,'edges':sorted(g.items())}
        if order:
            data['T']=[m.eval(t).as_long() for t in T]
        Path(__file__).with_name(save).write_text(json.dumps(data)+'\n')


if __name__=='__main__':
    n=int(sys.argv[1])
    cap=int(sys.argv[2]) if len(sys.argv)>2 else 2*n
    order=int(sys.argv[3]) if len(sys.argv)>3 else 0
    target=int(sys.argv[4]) if len(sys.argv)>4 else 0
    save=sys.argv[5] if len(sys.argv)>5 else ''
    search(n,cap,order,target,save)
