"""Identify the short inequalities responsible for a profile obstruction."""
import z3
from itertools import product
from fractions import Fraction as Q

def core(h,c,R,nu):
    m=1<<h
    s=z3.SolverFor('QF_LRA')
    s.set(timeout=20000)
    b=z3.RealVector('b',m)
    s.add(b[0]==1)
    s.add([x>=0 for x in b])
    for i in range(m//2):
        s.add(b[2*i]+b[2*i+1]==R*b[i])
    sub=[[j for j in range(i+1) if i&j==j] for i in range(m)]
    for i in range(m):
        for j in sub[i][:-1]:s.assert_and_track(b[i]<=b[j],f'down{i}_{j}')
    for a in range(1,1<<m,2):
        cols=[j for j in range(m) if a>>j&1]
        cut=[]
        for p in sub:
            j=0
            for k in p:
                if not a>>k&1:break
                j=k
            cut.append(j)
        # Only need families of target sets equal to the union of these initial sections.
        if set(cut)!=set(cols):continue
        for mask in range(1<<m):
            if mask&a!=a:continue
            src=[i for i in range(m) if mask>>i&1]
            diff=sum(nu*b[i]-b[cut[i]] for i in src)
            s.assert_and_track(diff<=c*sum(b[j] for j in cols),f'out{a}_in{mask}')
    ans=s.check()
    print('result',h,c,R,nu,ans,flush=True)
    if ans==z3.sat:
        model=s.model()
        print('B',*[round(float(model.eval(x).as_fraction()),7) for x in b])
    elif ans==z3.unsat:
        for q in s.unsat_core():
            x=str(q)
            if x.startswith('out'):
                col,src=map(int,x[3:].split('_in'))
                x='S'+str([i for i in range(m) if col>>i&1])+' A'+str([i for i in range(m) if src>>i&1])
            print(x)
if __name__=='__main__':
    for c,R,v in [(1,1.597,1.8584),(2,1.382,2.8889),(4,1.219,4.9068),(9,1.105,9.9417)]:
        core(3,c,Q(str(R)),Q(str(v)))
