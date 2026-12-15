"""Forward and reverse p-adic first-height pilots at a simple prime."""
from collections import Counter
from time import monotonic
from os import getenv
from audit_words import multiply


def pilot(b,p,M,stop,save=False):
    N=b*(b+1)
    assert N%p==0 and (N//p)%p
    T=N//p
    # Weight sum of run lengths, not counting the intervening inversions.
    A=[[] for _ in range(M+1)]
    R=[[] for _ in range(M+1)]
    P=[[] for _ in range(M+1)]
    C=Counter()
    def inc(key):
        C[key]+=1
        if C[key]%32768==0 and monotonic()>=stop:
            raise TimeoutError(dict(C))
    ident=(1,0,0,1)
    light={r:(r,N,N,0) for r in range(1,min(M,b-1)+1) if r%p}
    for r in range(p,min(M,b-1)+1,p):
        A[r].append(((r,),(r//p,T,T,0)))
    for r,H in light.items():
        P[r].append(((r,),H))
    L=[[] for _ in range(M//2+1)]
    L[0]=[((),ident)]
    units=[0]+[pow(i,-1,p) for i in range(1,p)]
    rho=M+1
    def make_atoms(v,K,w,H,m):
        inc('pairs')
        a,bb,c,d=multiply(K,H)
        assert a%p==0 and c%p
        j=a//p%p
        room=min(M-m,b-1)
        many=room>rho
        if many:
            choices=light
        elif j:
            first=-T*c*units[j]%p
            choices=range(first,room+1,p)
        else:
            return
        for r in choices:
            if r>room:
                break
            x=r*a+N*c
            if x%(p*p):
                if m+r+rho+1>M:continue
                scale=p
                where=P
            else:
                scale=p*p
                where=A
            inc('made')
            where[m+r].append((v+w+(r,),(x//scale,(r*bb+N*d)//scale,N*a//scale,N*bb//scale)))
    data=[[] for _ in range(p+1)]
    def index(m,w,J):
        a,b=J[:2]
        if a%p:
            key=(-b*units[a%p])%p
        else:
            key=p
        data[key].append((m-len(w),J))
    index(0,(),ident)
    def integral(m,rem,w,H):
        if rem<=M//2:
            for v,K in L[rem]:
                inc('words')
                a=K[0]*H[0]+K[1]*H[2]
                if a%p==0:
                    R[m].append((w+v,multiply(K,H)))
                index(m,w+v,multiply(K,H))
                if save:allwords[w+v]=multiply(K,H)
        else:
            for d in range(p,rem+1):
                if rem-d and rem-d<p:
                    continue
                for v,K in A[d]:
                    integral(m,rem-d,w+v,multiply(K,H))
    allwords={}
    rat=(0,0,())
    for m in range(1,M+1):
        if monotonic()>stop:raise TimeoutError((m,dict(C)))
        if m<=M//2:
            for d in range(p,m+1):
                for v,K in A[d]:
                    for w,H in L[m-d]:
                        z=v+w
                        J=multiply(H,K)
                        L[m].append((z,J))
                        if not J[0]%p:
                            R[m].append((z,J))
                        index(m,z,J)
                        if save:allwords[z]=J
                        inc('words')
        else:
            integral(m,m,(),ident)
        if R[m]:
            rho=min(rho,m)
        for z,J in A[m]:
            if len(z)*rat[1]>=rat[0]*m:
                rat=len(z),m,z
        for i in range(1,min(m,M-m-1)+1):
            if R[m] and P[i]:
                for w,K in R[m]:
                    for v,H in P[i]:
                        make_atoms(v,K,w,H,m+i)
            if i<m and P[m] and R[i]:
                for v,H in P[m]:
                    for w,K in R[i]:
                        make_atoms(v,K,w,H,m+i)
        C['R']+=len(R[m])
        C['A']+=len(A[m])
        C['P']+=len(P[m])
        if m%20==0 or m==M:
            print('tables',m,dict(C),'rho',rho,'ratio',rat[:2],round(monotonic()-t0,2),flush=True)
    return A,R,P,rat,allwords,data


def main():
    global t0
    t0=monotonic()
    b=int(getenv('BF_HEIGHTS'))
    m=int(getenv('BF_MASS','220'))
    p=int(getenv('BF_PRIME','19'))
    stop=t0+float(getenv('BF_SEC','60'))
    A,R,P,rat,allwords,data=pilot(b,p,m,stop,bool(getenv('BF_DIRECT')))
    print('Maximal length/mass',rat,flush=True)
    if getenv('BF_UP'):
        n,mass,w=rat
        C=int(getenv('BF_UP'))
        assert C*mass//(mass-n)+2<=m
        rho=min(i-len(w) for i,row in enumerate(R) for w,J in row)
        for sign in (1,-1):
            ascent(b,p,rho,data,sign,C,stop)
    if getenv('BF_DIRECT'):
        import audit_words as aw
        assert m%2==0
        # Reference has two parity caps m/2. Compare their intersection.
        alph=aw.Alphabet(p,1,b*(b+1),min(m,b-1))
        old=aw.energy
        try:
            aw.energy=lambda z,anchor:0
            tab,ct=aw.tables(alph,m//2,0,0,m,10**9,lambda z:True,0,stop)
        finally:
            aw.energy=old
        filtered={z:J for z,mass,c,J in tab if mass<=2*m}
        allwords={w:H for w,H in allwords.items() if max(sum(w[::2]),sum(w[1::2]))<=m//2}
        assert len(filtered)==len(allwords) and filtered==allwords,(len(filtered),len(allwords))
        print('matched all products',len(filtered))


def ascent(b,p,rho,data,sign,C,stop):
    # Each step in this search is an integral word followed by an individual light.
    T=b*(b+1)//p
    inv=[0]+[pow(i,-1,p) for i in range(1,p)]
    for row in data:row.sort(key=lambda z:z[0])
    steps=0
    best={0:0}
    def walk(x,y,gain,cost):
        nonlocal steps
        steps+=1
        if steps%16384==0 and monotonic()>=stop:
            raise TimeoutError((steps,best))
        key=(x*inv[y%p])%p if y%p else p
        for c,(a,d,e,f) in data[key]:
            place=cost+c
            if place>C:break
            h=(a*x+d*y)//p
            k=T*(e*x+f*y)
            room=min(C-place+1,b-1)
            # Gains and zeros. A zero must afford the next resonance.
            first=(-k*inv[h%p])%p
            if first:
                for r in range(first,room+1,p):
                    val=place+r-1
                    if best.get(gain+1,C+1)>val:best[gain+1]=val
                    walk((r*h+k)//p,T*h,gain+1,val)
            if C>=place+rho:
                for r in range(1,min(room,C-place-rho+1)+1):
                    if not r%p or r%p==first:continue
                    walk(r*h+k,p*T*h,gain,place+r-1)
    walk(1,sign,0,0)
    print('ascent',sign,steps,best,round(monotonic()-t0,2),flush=True)
    return best
