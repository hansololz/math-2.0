"""Stationary leading-prefix relaxations for averaged growth.
Z3 results are exploratory and not proofs of realizability.
"""
import z3
from time import perf_counter
from fractions import Fraction as Q
from sys import argv

def feasible(h,c,R,nu,kind=1,timeout=15000,show=False):
    m=1<<h
    s=z3.SolverFor('QF_LRA')
    s.set(timeout=timeout)
    b=z3.RealVector('b',m)
    s.add(b[0]==1)
    s.add([x>=0 for x in b])
    for i in range(m//2):
        s.add(b[2*i]+b[2*i+1]==R*b[i])
    sub=[[j for j in range(i+1) if i&j==j] for i in range(m)]
    for i in range(m):
        s.add([b[i]<=b[j] for j in sub[i][:-1]])
    if kind==0:
        # For each threshold, compare the cost of projecting every input
        # onto its largest submask below that threshold.
        for k in range(1,m+1):
            proj=[max(j for j in sub[i] if j<k) for i in range(m)]
            s.add(nu*sum(b)<=c*sum(b[:k])+sum(b[j] for j in proj))
            for a in range(1,k+1):
                if a & (a-1):continue
                w=[i for i in range(m) if proj[i]<a]
                s.add(nu*sum(b[i] for i in w)<=c*sum(b[:a])+sum(b[proj[i]] for i in w))
    else:
        y={(i,j):z3.Real(f'y{i}_{j}') for i in range(m) for j in sub[i]}
        s.add([x>=0 for x in y.values()])
        for i in range(m):
            s.add((nu-1)*b[i]==sum(y[i,j] for j in sub[i]))
            for j in sub[i][:-1]:
                s.add(sum(y[i,k] for k in sub[i] if k>j)<=b[j]-b[i])
            incoming=sum(y[k,i] for k in range(m) if (k&i)==i)
            s.add(incoming<=c*b[i],incoming-y[i,i]<=b[i])
            for j in sub[i][:-1]:
                s.add(incoming<=b[j])
    t=perf_counter()
    result=s.check()
    if show:
        print('result',h,c,R,nu,kind,result,round(perf_counter()-t,3))
        if result==z3.sat:
            model=s.model()
            print('B',*[round(float(model.eval(x).as_fraction()),6) for x in b],flush=True)
    return str(result)

if __name__=='__main__':
    t=perf_counter()
    for h in range(int(argv[1]),int(argv[2])+1):
        for c,R in [(1,Q(1597,1000)),(2,Q(1382,1000)),(4,Q(1219,1000)),(9,Q(1105,1000))]:
            for k in range(2):
                a=Q(1);b=(2+c)/R
                for i in range(12):
                    nu=(a+b)/2 if i else b
                    res=feasible(h,c,R,nu,k,5000)
                    if res=='sat':
                        a=nu
                        if i==0:break
                    elif res=='unsat':b=nu
                    else:break
                    assert perf_counter()-t<900
                print(h,c,float(R),k,res,i,round(float(a),6),round(float(b),6),round(float(R*b),6),round(perf_counter()-t,2),flush=True)
