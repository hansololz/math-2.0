"""Exact cutting plane search for small projected inequalities.
Enumerate downsets of prefixes for target sets and separate input charges.
The resulting inequalities are necessary conditions for asymptotic saturation.
"""
from fractions import Fraction as Q
from time import perf_counter
from sys import argv
import z3

def subsets(h):
    if h==0:return [(),(0,)]
    lower=subsets(h-1)
    p=1<<(h-1)
    return [a+tuple(p+j for j in b) for a in lower for b in lower if set(b)<=set(a)]

def cuts(h,c,R,v,secs=20,print_core=True):
    start=perf_counter()
    m=1<<h
    s=z3.Solver()
    s.set(timeout=8000)
    b=z3.RealVector('b',m)
    s.add(b[0]==1)
    s.add([x>=0 for x in b])
    for i in range(m//2):
        s.add(b[2*i]+b[2*i+1]==R*b[i])
    sub=[[j for j in range(i+1) if i&j==j] for i in range(m)]
    desc={}
    def add(x,name):
        if print_core:
            n='u'+str(len(desc))
            desc[n]=name
            s.assert_and_track(x,n)
        else:s.add(x)
    for i in range(m):
        for j in sub[i][:-1]:
            add(b[i]<=b[j],f'down{i}_{j}')
    sets=subsets(h)[1:]
    for t in range(100):
        z=s.check()
        if z!=z3.sat:break
        sol=s.model()
        B=[sol.eval(x).as_fraction() for x in b]
        C=[min([c*B[i]]+[B[j] for j in sub[i][:-1]]) for i in range(m)]
        X={i:next(j for j in sub[i][:-1] if B[j]==C[i]) for i in range(m) if C[i]<c*B[i]}
        Cb=[b[X[i]] if i in X else c*b[i] for i in range(m)]
        cnt=0
        for r in sets:
            D={}
            for i in range(m):
                best=-1
                for j in sub[i]:
                    if j not in r:break
                    if best<0 or B[j]<B[best]:best=j
                if best>=0 and B[best]<v*B[i]:D[i]=best
            if sum(v*B[i]-B[j] for i,j in D.items())>sum(C[j] for j in r):
                add(sum(v*b[i]-b[j] for i,j in D.items())<=sum(Cb[j] for j in r),(r,D,{j:X[j] for j in r if j in X}))
                cnt+=1
                if cnt>=6:break
        if not cnt:break
        if perf_counter()-start>secs:
            z=z3.unknown
            break
    print('result',h,c,R,v,z,t,round(perf_counter()-start,3),flush=True)
    if print_core:
        if z==z3.unsat:
            for k in s.unsat_core():print(desc[str(k)])
        if z==z3.sat:print('B',*[round(float(x),7) for x in B])
    return str(z)
if __name__=='__main__':
    for c,R,v in [(1,1.597,1.855),(2,1.382,2.8731),(4,1.219,4.8934),(9,1.105,9.9286)]:
        cuts(4,c,Q(str(R)),Q(str(v)))
