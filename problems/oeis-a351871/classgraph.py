"""Survival test for a bounded gcd alphabet by reverse reachability."""
from math import gcd,lcm
from array import array
from time import perf_counter
def run(A,M=None):
    tic=perf_counter()
    M=M or lcm(*A)
    assert all(M%v==0 for v in A)
    GS=[gcd(i,M) for i in range(M)]
    V={d:[g for g in A if d%g==0] for d in set(GS)}
    alive=bytearray(M*M)
    # First remove exactly the permutation cycles consisting entirely of g=1
    Q=array('I')
    for x in range(M):
        for y in range(M):
            d=gcd(x,GS[y])
            if d==1:continue
            if d in A:alive[M*x+y]=1
            else:Q.append(M*x+y)
            u,v=x,y
            while True:
                u,v=(v-u-1)%M,u
                if gcd(u,GS[v])>1:break
                alive[M*u+v]=1
    blocked=len(Q)
    for i in range(M*M):
        if not alive[i] and gcd(i//M,GS[i%M])==1:Q.append(i)
    base=len(Q)
    depth=0
    j=0
    while j<len(Q):
        end=len(Q)
        while j<end:
            y,z=divmod(Q[j],M)
            j+=1
            d=GS[y]
            for g in V[d]:
                x=(g*(z-g)-y)%M
                w=M*x+y
                if alive[w] and gcd(x,d)==g:
                    Q.append(w)
                    alive[w]=0
        depth+=1
    left=sum(alive)
    assert left+len(Q)==M*M
    print(A[-1],M,blocked,base-blocked,depth-1,left,perf_counter()-tic,flush=True)
    return alive
if __name__=='__main__':
    for s in (1,2):
        for b in range(3,11,s):
            run(list(range(1,b+1,s)))
