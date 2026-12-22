"""Sparse degree six. Force the zero middle coefficient instead of testing all pairs."""
from quintic import *
from collections import defaultdict
def sparse(N,B,heads):
    ls=defaultdict(list)
    for b,f,p,y0,u1 in lowers(N,B):
        if f: ls[f].append((b,y0,u1))
    for a in heads:
        counts=Counter()
        for _,c,f,p,u4,u3 in uppers(a,N):
            if not f or not u3:continue
            counts['heads']+=1
            for b,y0,u1 in ls[f]:
                if (a+c+f+b)%3 or a*b%5 or (u1*u4)%u3:continue
                counts['middle']+=1
                u2=-(u1*u4//u3)
                if y0*u3+2*u1*u2<=0 or u1**2+y0*u2<=0:continue
                if u3*u3+2*u2*u4<=0:continue
                counts['positive']+=1
                A=[b,f,c,0,0,0,a]
                v=coefficients(A)
                Y=[y0,2*u1,2*u2,2*u3,2*u4]
                sqy=square(Y)
                if 5*sqy[2]==4*v[2]:
                    counts['coefficient2']+=1
                    for h in [14,21]:
                        assert direct(A,h)==eval_poly(v,10**h)
                    if all(5*sqy[j]==4*v[j] for j in range(1,9)):
                        print("SOLUTION",A,Y)
                        return
        print(a,dict(counts),flush=True)
if __name__=='__main__':
    import sys
    sparse(100000,99999,[int(a) for a in sys.argv[1:]])
