"""Experiments with integral consecutive subwords at p exactly dividing N."""
from collections import defaultdict,Counter
from itertools import product
from time import monotonic


def mult(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def join(p,T,L,K):
    # K is integral with K[0] divisible by p. L maps first,
    # represented as (a,b,c,d) for [[a/p,b],[c,p*d]].
    a,b,c,d=L
    x,y,z,w=K
    assert not x%p and a%p
    x//=p
    return x*a+y*c, z*a+p*w*c, x*b+y*d,z*b+p*w*d


def grow(p,T,s,alpha,beta,gamma,delta):
    return s*alpha+T*beta,s*gamma+T*delta,T*alpha,T*gamma


def first(alpha,beta,p,T):
    if alpha%p==0:
        return None
    residue=(-T*beta*pow(alpha,-1,p))%p
    assert residue
    return residue


def direct(p,T,w):
    D=1
    M=(1,0,0,1)
    for r in w:
        M=mult((r,p*T,p*T,0),M)
        D*=p
    return tuple(a//D for a in M) if all(not a%D for a in M) else None


def costs(w):
    return sum(w[::2]),sum(w[1::2])


def plan(B,s,p,n,kmin,kmax,extra=None,wall=20,budget=200000,verify=False,trace=False,rmin=0):
    """Enumerate integral substrings. n is a minimum outside length."""
    start=monotonic()
    N=B*(B+1)
    assert N%p==0 and N%(p*p)
    T=N//p
    lim=s-max(0,(n-1)//2)
    excess=2*s-kmin
    depth=kmax-n
    atom=defaultdict(list)
    integ=defaultdict(list)
    res=defaultdict(list)
    cen=Counter()
    done=0
    def save(table,d,a,b,w,M):
        cen['saved']+=1
        if cen['saved']>budget:
            raise OverflowError('table cap')
        if verify:
            assert costs(w)==(a,b) and M==direct(p,T,w)
        table[d].append((a,b,w,M))

    def ok(w):
        cen['ok']+=1
        if not cen['ok']%2048 and monotonic()-start>wall:
            raise TimeoutError('time limit')
        return extra is None or extra(w)

    for t in range(p,lim+1,p):
        if ok((t,)):
            save(atom,1,t,0,(t,),(t//p,T,T,0))

    lower=[0]
    def connect(d,a,b,w,M):
        # A light block followed by a resonant integral word and one
        # original light. Close integrally, or extend through a plateau.
        cen['connect']+=1
        if not cen['connect']%8192 and monotonic()-start>wall:
            raise TimeoutError('time limit')
        rest=d-len(w)-1
        if 2*lim-a-b < lower[rest+1]:
            return
        for j in range(1,rest+1):
            if j<rest and j+2>rest:
                continue
            # Every remaining separating resonant block has at
            # least rmin units of excess. Sorted sums allow a break.
            tail=1+lower[rest-j]
            maxsum=2*lim-a-b-tail
            if maxsum<rmin+j:
                continue
            for x,y,r,K in res[j]:
                if x+y>maxsum:
                    break
                u,v=(a+y,b+x) if len(w)%2 else (a+x,b+y)
                if max(u,v)>lim:
                    continue
                length=len(w)+j+1
                room=min(lim-(u if length%2 else v),excess+length-u-v,2*lim-u-v-tail+1)
                if room<=0:
                    continue
                h=join(p,T,M,K)
                if j==rest:
                    r0=first(h[0],h[1],p,T)
                    if r0 is None:
                        continue
                    choices=range(r0,room+1,p)
                else:
                    choices=range(1,room+1)
                for t in choices:
                    if not t%p:
                        continue
                    U,V=(u+t,v) if length%2 else (u,v+t)
                    z=w+r+(t,)
                    a1,b1,c1,d1=grow(p,T,t,*h)
                    if not a1%p:
                        if j==rest and ok(z):
                            save(atom,d,U,V,z,(a1//p,b1,c1,p*d1))
                    elif j<rest and ok(z):
                        connect(d,U,V,z,(a1,b1,c1,d1))

    def build(d):
        # Cheapest possible sequence of resonant integral blocks,
        # each followed by a light. Index by their combined length.
        while len(lower)<d:
            i=len(lower)
            lower.append(min((res[j][0][0]+res[j][0][1]+1+lower[i-j-1]
                              for j in range(1,i) if res[j]),default=2*s+1))
        if d>2:
            for t in range(1,lim+1):
                if t%p:
                    connect(d,t,0,(t,),(t,T,T,0))
        atom[d].sort(key=lambda t:t[0]+t[1])
        integ[d].extend(atom[d])
        for i in range(1,d):
            for a,b,w,M in atom[i]:
                for x,y,r,K in integ[d-i]:
                    if x+y+a+b>2*lim:
                        break
                    cen['pair']+=1
                    if not cen['pair']%8192 and monotonic()-start>wall:
                        raise TimeoutError('time limit')
                    u,v=(a+y,b+x) if i%2 else (a+x,b+y)
                    if max(u,v)<=lim and u+v-d<=excess and ok(w+r):
                        save(integ,d,u,v,w+r,mult(K,M))
        integ[d].sort(key=lambda t:t[0]+t[1])
        for item in integ[d]:
            if not item[-1][0]%p:
                res[d].append(item)

    for d in range(1,depth+1):
        build(d)
        done=d
        if trace:
            print(d,len(atom[d]),len(integ[d]),len(res[d]),cen['saved'],cen['pair'],
                  round(monotonic()-start,2),flush=True)
    return atom,integ,res,cen


def control():
    for B,p,s in ((6,3,5),(10,5,7),(12,3,8),(14,7,9),(9,2,7),(16,17,8)):
        _,ints,_,_=plan(B,s,p,0,0,5,verify=True)
        for k in range(1,6):
            full={w for w in product(range(1,s+1),repeat=k) if max(costs(w))<=s
                  and direct(p,B*(B+1)//p,w)}
            assert len(ints[k])==len(full)
            assert full=={w for a,b,w,K in ints[k]}
    print('direct checks pass',flush=True)
