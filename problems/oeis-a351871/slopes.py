"""Exhaustive forward images of parity-restricted intervals."""
from math import gcd
from time import perf_counter
def run(H,verbose=False,steps=100):
    tic=perf_counter()
    radius=12*H*H
    div=[[] for _ in range(2*H+1)]
    for g in range(1,2*H+1):
        for s in range(g,2*H+1,g):
            if s//g<=H and (s-g)%2==0:div[s].append(g)
    C={(x,y):[(-radius+(x+y)%2,radius-(x+y)%2)] for x in range(1,H+1) for y in range(1,H+1) if gcd(x,y)==1}
    for i in range(1,steps+1):
        D={}
        for (x,y),I in C.items():
            s=x+y
            if not s%2 and any(a<=0<=b for a,b in I):
                D.setdefault((y,1),[]).append((y*s,y*s))
            for g in div[s]:
                z=s//g
                R=(y+z)%2
                q=g*y
                t=None
                for a,b in I:
                    lo=q-b//g
                    hi=q+(-a)//g
                    lo+=(lo+R)%2
                    hi-=(hi+R)%2
                    if lo>hi:continue
                    if t is None:t=D.setdefault((y,z),[])
                    if (q-R)%2==0 and lo<=q<=hi:
                        if lo<q:t.append((lo,q-2))
                        if hi>q:t.append((q+2,hi))
                    else:t.append((lo,hi))
        for k,I in D.items():
            if len(I)<2:continue
            I.sort()
            out=[]
            a,b=I[0]
            for x,y in I[1:]:
                if x<=b+2:b=max(b,y)
                else:out.append((a,b));a,b=x,y
            out.append((a,b))
            D[k]=out
        D={k:v for k,v in D.items() if v}
        if verbose and (i<=10 or i%10==0):
            print('partial',H,i,len(D),sum(map(len,D.values())),perf_counter()-tic,flush=True)
        if not D or D==C:break
        C=D
    print('end',H,i,len(D),sum(map(len,D.values())),perf_counter()-tic,flush=True)
    if D:print(list(D.items())[:3],flush=True)
if __name__=='__main__':run(100,True)

