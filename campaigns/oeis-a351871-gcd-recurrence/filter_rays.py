from rays import *
from math import lcm
def filters(a,b,e):
    x,y,u,v=b,1,0,a+b
    out=[]
    for g in e[3][1:]:
        r=pow(x,-1,y)
        s=(1-r*x)//y
        w=r*u+s*v
        L=abs(x*v-y*u)
        out.append((w,L,g))
        x,y,u,v=y,(x+y)//g,v,(u+v)//g+g
    return out
def ok(L):
    # solve exact divisor congruences, then residual prime exclusions
    T=0
    M=1
    for w,z,g in L:
        h=gcd(M,g)
        if (T+w)%h:return False
        T+=M*((-(T+w)//h*pow(M//h,-1,g//h))%(g//h))
        M=lcm(M,g)
    # necessary only
    return all(gcd(T+w,gcd(z,M))==g for w,z,g in L)
def graph(H,P):
    adj={}
    for a in range(1,H+1):
        for b in range(1,H+1):
            if gcd(a,b)>1:continue
            L=[e for e in edges(a,b,H,P) if ok(filters(a,b,e))]
            if L:adj[a,b]=L
    print('vertices',len(adj),flush=True)
    while True:
        targets={e[:2] for L in adj.values() for e in L}
        Q={k:[e for e in L if e[:2] in adj and any(ok(filters(*k,e)+[(w+e[2],z,g) for w,z,g in filters(*e[:2],f)]) for f in adj[e[:2]])] for k,L in adj.items() if k in targets}
        Q={k:L for k,L in Q.items() if L}
        if Q==adj:break
        adj=Q
    print('core',len(adj),sum(map(len,adj.values())),flush=True)
    for k,L in list(adj.items())[:5]:print(k,L[:4],flush=True)
    return adj
if __name__=='__main__':
    for H,P in [(50,16),(100,25),(250,35)]:graph(H,P)
