"""Dyadic lookahead for the first pole at 11 on the reverse 196 row."""
from array import array
from random import Random

N=48620
T=N//11
A=(N//4)**2
D=14
INF=1000
K=11*D


def transition(u,r):
    if r%11:
        return 0
    x=(r//11+T*u)%11
    return T*pow(x,-1,11)%11 if x else 11


def steps(a,h,x):
    # Pressure a=v2(U) < 4, X=V/U mod 2^h with h >= 5.
    # Keep just the low h-4 bits after a step.
    mod=1<<(h-4)
    div=1<<(4-a)
    for r in range((-x-1)%div+1,122,div):
        v=(x+r)&31
        if not v:
            continue
        c=(v&-v).bit_length()-1
        t=a+c-4
        assert 0<=t<=a and c<=4
        y=(A<<(4-c))*pow((x+r)>>c,-1,mod)%mod
        yield r,t,y


def build(fees):
    cost=[r-1-sum(fees[p][r] for p in (5,13,17)) for r in range(122)]
    assert min(cost[1:])>=0
    moves={r:[transition(u,r) for u in range(11)] for r in range(11,122,11)}
    # No dyadic restriction. One light option, since 1 has zero cost.
    base=array('H',[INF])*K
    for d in range(1,D):
        for u in range(11):
            C=base[d-2] if d>=2 else INF
            for r,row in moves.items():
                w=row[u]
                C=min(C,cost[r]+(base[w*D+d-1] if w!=11 else 0))
            base[u*D+d]=C
    old=base*8
    for h in (5,9,13):
        new=array('H')
        for a in range(4):
            for x in range(1<<h):
                light=INF
                high=[]
                for r,t,y in steps(a,h,x):
                    i=((t<<(h-4))+y)*K
                    if r%11:
                        if h==5 and cost[r]>=light:
                            continue
                        light=min(light,cost[r])
                    high.append((i,cost[r],r))
                # All lights lead to ray zero at a loss of two.
                common=[INF]*D
                for i,f,r in high:
                    if r%11:
                        for d in range(2,D):
                            z=f+old[i+d-2]
                            if z<common[d]:
                                common[d]=z
                row=common*11
                for i,f,r in high:
                    if r%11:
                        continue
                    for u,w in enumerate(moves[r]):
                        j=u*D
                        if w==11:
                            for d in range(1,D):
                                if f<row[j+d]:
                                    row[j+d]=f
                        else:
                            idx=i+w*D
                            for d in range(1,D):
                                z=f+old[idx+d-1]
                                if z<row[j+d]:
                                    row[j+d]=z
                new.extend(row)
        old=new
    assert len(old)==4*8192*K and old.itemsize==2
    return old


def control(fees):
    table=build(fees)
    # Explicit high-terminated strings. Construct admissible dyadic
    # states by inverse recurrence from a unit penultimate top.
    rng=Random(4862011)
    hits=0
    tested=[0]*4
    for i in range(70000):
        suffix=[rng.randint(1,121) for _ in range(rng.randint(0,4))]
        suffix+=rng.choice([[11,33,11],[121],[33,11,11],[11,11,33]])
        path=suffix+[rng.randint(1,121) for _ in range(5)]
        x,y=1,-path[-1]-N
        mod=1<<26
        inv=pow(A,-1,mod)
        for r in reversed(path[:-1]):
            x,y=(y*inv)%mod,(16*x-r*y*inv)%mod
        if x%16==0:continue
        a=(x&-x).bit_length()-1
        assert y%(1<<a)==0
        v=((y>>a)*pow(x>>a,-1,8192))%8192
        tested[a]+=1
        for u in (0,rng.randrange(11)):
            b,c=1,u
            f=d=0
            for r in suffix:
                b,c=r*b+N*c,N*b
                if r%11==0:
                    b//=11
                    c//=11
                d+=1+(r%11!=0)
                f+=r-1-sum(fees[p][r] for p in (5,13,17))
                if b%11==0:
                    assert c%11
                    if d<D:
                        k=((a*8192+v)*11+u)*D
                        assert max(table[k+d:k+D])<=f
                        hits+=1
                    break
    print("First pole controls",hits,tested,flush=True)
    assert hits>5000 and min(tested)>500
    for a in range(4):
        print("rigid",a,[sum(table[((a*8192+x)*11)*D+d]>180
              for x in range(8192)) for d in range(3,14,2)],flush=True)
