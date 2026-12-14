"""Exploratory center expansion for small cofactors. Not a Lean certificate."""
from math import gcd, prod
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from sympy import factorint


def high_words(m):
    def walk(w,x,y):
        for u in range(1,m-x):
            yield w+(u,)
            yield from walk(w+(u,),y,x+u)
    return walk((),0,0)


def mat(w,t):
    a,b,c,d=1,0,0,1
    for z in w:
        u,r=z.numerator,t*z.denominator
        a,b,c,d=a*u+b*r,a*r,c*u+d*r,c*r
    return a,b,c,d


def moments(word):
    A,B,U,V=0,0,0,0
    for i,k in enumerate(word):
        if i%2:
            B+=k
            U+=A*k
        else:
            A+=k
            V+=B*k
    return A,B,U,V


def boundary(m,w):
    # At sigma=s/q with max(A,B) <= sigma < m, each count is <sigma²/2+sigma/(4q).
    # The function sigma²/2 - A*sigma increases above A. If a prefix would
    # exceed m²/2 at m by >=1/2, impossible for q>=m.
    for k in range(1,len(w)+1):
        A,B,U,V=moments(w[:k])
        if 2*max(U+A*(m-B),V+B*(m-A))>m*m:
            return False
    return True


@lru_cache(None)
def table(m,sign=1):
    rows={}
    for w in high_words(m):
        a,b,c,d=mat(w,sign*m)
        possibilities=[('I',a)]
        if boundary(m,w):
            possibilities.append(('L',a-c))
        if boundary(m,w[::-1]):
            possibilities.append(('R',a+b))
        for typ,v in possibilities:
            assert v, (m,typ,w)
            for p in factorint(abs(v)):
                rows.setdefault(int(p),[]).append((typ,w))
    return rows


def sole(m,p,sign,typ,w):
    # Every prospective extra resonance in either remaining tail needs disjoint
    # high positions. This simple capacity test also covers a partial end block.
    for t,v in table(m,sign)[p]:
        if t==typ and typ!='I':
            continue
        if sum(w)+sum(v)<=2*(m-1):
            return False
    return True


def finish(K,i):
    a,b,c,d=K
    return (a-c,b-d,0,0) if i==0 else (a+b,0,c+d,0)


def add(K,i,u,v):
    a,b,c,d=K
    return (u*a+v*c,u*b+v*d,v*a,v*b) if i==0 else (u*a+v*b,v*a,u*c+v*d,v*c)


class Limit(Exception):
    pass


def search(m,p,sign,typ,center,E,e=None,cap=50000,maxden=10**10,trace=False,relax=False,sieve=True,light=False):
    # e=None means all e>=E with T=sign*m modulo p^E.
    assert sole(m,p,sign,typ,center) or relax
    q=p**(e or E)
    assert q>=m
    T=m*(m*q+sign)
    t=T if e else sign*m
    mod=p**E
    k=mat(center,t)
    levels=[p,p]
    if typ!='I':
        side=int(typ=='R')
        levels[side]=0
        k=finish(k,side)
    counts=Counter()
    front=[]
    def step(K,l,r,w,depth):
        counts['nodes']+=1
        counts['depth']=max(counts['depth'],depth)
        if counts['nodes']>cap:
            raise Limit('node limit')
        a,b,c,d=K
        if e and (l>q or r>q):
            counts['exponent']+=1
            return
        if a%gcd(mod,c*l,b*r,d*l*r):
            counts['mod']+=1
            return
        A,B,U,V=moments(w)
        if max(A,B)>=m:
            counts['weight']+=1
            return
        if not l and not r:
            if A!=B or prod(z.numerator for z in w)<T:
                counts['closed']+=1
                return
            if e and a!=0:
                counts['exact']+=1
                return
        if not l:
            U+=A*(m-B)
            V+=B*(m-A)
        elif not r:
            U+=B*(m-A)
            V+=A*(m-B)
        if (4*max(U,V)-2*m*m)*q>=m:
            counts['order']+=1
            return
        if a%mod:
            x=a
            j=0
            while x%p==0:
                x//=p
                j+=1
            counts['required']=max(counts['required'],j+1)
        if (not l and not r) or not a%mod:
            counts['open']+=1
            if len(front)<3:
                front.append((l,r,w,K))
            return
        i=int(not l or (r>0 and gcd(b*r,mod)<gcd(c*l,mod)))
        D=(l,r)[i]
        counts['D']=max(counts['D'],D)
        if D>maxden:
            raise Limit(('denominator',D,w))
        if depth>180:
            raise Limit('depth')
        def child(M,L,W):
            step(M,L if i==0 else l,r if i==0 else L,W,depth+1)
        child(K,D*p,w)
        rem=m-(B if i==0 or len(w)%2 else A)
        # In either continuation mode the new top-left entry U*a+D*t*C
        # must be zero modulo this divisor. All remaining first coordinates
        # are units. Solve the linear congruence before enumeration.
        C,B,R = (b,c,l) if i else (c,b,r)
        H = gcd(mod,D*t*a,R*B,R*D*t*d) if sieve else 1
        g = gcd(a,H)
        if D*t*C % g:
            counts['no_residue']+=1
            return
        step_size = H//g
        first = (-D*t*C//g * pow(a//g,-1,step_size))%step_size
        for u in range(first or step_size,m*D,step_size):
            if u>=rem*D:
                break
            if not u%p:
                continue
            z=F(u,D)
            ww=w+(z,) if i else (z,)+w
            M=add(K,i,u,D*t)
            child(finish(M,i),0,ww)
            child(M,p if light else 1,ww)
    try:
        step(k,*levels,center,0)
    except Limit as ex:
        counts['limit']+=1
        front.append(ex.args[0])
    if trace:
        print(m,p,sign,typ,center,'e',e,'E',E,counts,front[:1])
    return counts,front


if __name__=='__main__':
    for p,blocks in sorted(table(3).items()):
        print(p,blocks)
        for typ,w in blocks:
            if sole(3,p,1,typ,w):
                search(3,p,1,typ,w,16,trace=True)
