"""Finite linear relaxations of one diagonal step. Feasibility alone
does not imply that a family of these profiles can be realized.
Widths count the number of tracked leading bits after the projection.
"""
import sys
import z3
from fractions import Fraction as Q
from time import perf_counter

def solve(l,r,mode):
    m=1<<l
    s=z3.SolverFor('QF_LRA')
    s.set(timeout=65000)
    b=z3.RealVector('b',2*m)
    d=z3.RealVector('d',2*m)
    ratio=Q(1,1)/r-1
    lam=2+ratio
    c={(i,j):z3.Real(f'c{i}_{j}') for i in range(2*m) for j in range(2*m) if i&j==j}
    s.add([x>=0 for x in b+d+list(c.values())])
    s.add(sum(d[:m])==1)
    for i in range(2*m):
        s.add(b[i]==d[i]+sum(x for (p,k),x in c.items() if p==i))
        u=[j for j in range(i) if i&j==j]
        for j in u:
            s.add(b[j]>=b[i],d[j]>=d[i])
            s.add(sum(x for (p,k),x in c.items() if p==i and k>j)<=d[j]-d[i])
        incoming=sum(x for (p,k),x in c.items() if k==i)
        s.add(incoming<=ratio*d[i],incoming-c[i,i]<=d[i])
        for j in u:s.add(incoming<=d[j])
    for i in range(m):
        s.add(b[2*i]+b[2*i+1]==lam*d[i])
    if mode:
        # Optional product scale for the next larger and smaller windows.
        sigma=z3.RealVal(str(mode))
        for j in range(l):
            h=1<<j
            s.add(sum(b[:h])==sigma*sum(b[:2*h]),sum(d[:h])==sigma*sum(d[:2*h]))
        s.add(sum(b[:m])==sigma*lam,sum(d)*sigma==1)
    start=perf_counter()
    res=s.check()
    print(l,r,mode,res,'seconds',round(perf_counter()-start,2),flush=True)
    if res==z3.sat and m<=8:
        model=s.model()
        val=lambda x: round(float(model.eval(x).as_fraction()),6)
        print('B',list(map(val,b)),'D',list(map(val,d)))
        print('C',[(p,k,val(x)) for (p,k),x in c.items() if val(x)],flush=True)
if __name__=='__main__':
    for l in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for r,t in [(Q(1,2),Q(626,1000)),(Q(1,3),Q(722,1000)),(Q(1,5),Q(821,1000)),(Q(1,10),Q(905,1000))]:
            solve(l,r,0)
            solve(l,r,t)
