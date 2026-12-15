"""Auxiliary-prime mark automata for cap three. Start at marks 02 or 20.
An edge is defined at a residue unless an input pair is (0,0) at the prime.
"""
from math import gcd
from collections import Counter
def labels(group):
    if group==2:return (2,1,3)
    assert group==20
    return (2,3,1)

def words(group):
    w=labels(group)
    return (w,w+(2,1,1)*(1 if group==2 else 5))

def matrices(group,p):
    out=[]
    for word in words(group):
        table=[]
        for i in range(p*p):
            x,y=divmod(i,p)
            for g in word:
                if x==y==0:break
                x,y=y,(g+pow(g,-1,p)*(x+y))%p
            else:
                table.append(p*x+y if x+y else -1)
                continue
            table.append(-1)
        assert len(set(table)-{-1})==sum(j>=0 for j in table)
        out.append(table)
    return out

def stats(group,p):
    u,v=matrices(group,p)
    active=set(range(1,p*p))
    while True:
        f={j for i in active for j in (u[i],v[i]) if j in active}
        f={i for i in f if u[i] in f or v[i] in f}
        if f==active:break
        active=f
    print(group,p,len(active),Counter((u[i] in active)+(v[i] in active) for i in active))
    for a in [u,v]:
        s=active.copy()
        while (t:={a[i] for i in s if a[i] in s})!=s:s=t
        print('monochromatic',len(s))

if __name__=='__main__':
    for g in (2,20):
        for p in (5,7,11,13,17,19,23,29,31):stats(g,p)
