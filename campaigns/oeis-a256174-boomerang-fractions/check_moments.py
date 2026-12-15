"""Control the signed moment inequalities on actual words, and replay public data."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from random import Random
import json
import os

from moments import initial, refined, bound6, spectral, variance_ok, rank_test, modes_exclude


def counts(word):
    n=len(word)
    u=[0]*(n+1)
    v=[0]*(n+1)
    u[0]=v[0]=1
    for i,bit in enumerate(word):
        x,y=(u,v) if bit else (v,u)
        for j in range(1,i+2):
            x[j]+=y[j-1]
    D=[a+b for a,b in zip(u,v)]
    d=[a-b for a,b in zip(u,v)]
    if d[2]<0:
        d=[-z for z in d]
    return D,d


def control(word):
    s=len(word)//2
    assert sum(word)==s
    D,d=counts(word)
    assert D[1]==2*s and D[2]==s*s and abs(d[1])==0
    assert 4*D[4]==4*s*D[3]+d[2]**2-s**4
    assert 4*D[6]+2*s*s*D[4]-4*s*D[5]-D[3]**2+d[3]**2==2*d[2]*d[4]
    assert 2*D[5]<=s*D[4] and D[3]%2==0 and D[5]%2==0
    assert variance_ok(s,D[3],d[2],d[3])
    if not D[4]:
        assert sum(x!=y for x,y in zip(word,word[1:]))<=2
        return
    b=s+1
    N=b*(b+1)
    U=sum(F(D[i],N**(i-6)) for i in range(6,len(D),2))
    W=sum(F(D[i],N**(i-5)) for i in range(5,len(D),2))
    E=F(D[4],s*s)
    Z=F(D[6],s*s)
    M=F(D[8],s*s)
    assert U>=E*D[4]-F(D[4]*s*s,16)
    assert any(D5==D[5] and D6==D[6] and ml<=M<=mh
               for D5,D6,ml,mh in bound6(b,s,D[3],d[2],D[4],U,W))
    Q=F(D[3],s)-2*E
    A=E*Q+2*Z-F(D[5],s)
    K=F(D[7],s)-2*M-Z*Q+E*A
    spec=spectral(E,Z,M,M)
    assert spec is not None
    assert rank_test(s,D[3],d[2],E,Z,D[5],d[3],d[4],d[5],F(0),*spec,A,K,K)


def test():
    trials=0
    for s in range(4,8):
        for inds in combinations(range(2*s),s):
            control([int(i in inds) for i in range(2*s)])
            trials+=1
    rng=Random(256174)
    for s in (8,12,20,35,50,83):
        for i in range(30):
            word=[0,1]*s
            rng.shuffle(word)
            control(word)
            trials+=1
    print('Actual balanced word controls passed',trials,flush=True)


def special_114(s,u,v):
    # Among the published survivors test v_23(L)>=31.
    if s!=97 or u%23**31 or v%23==0:
        return False
    # The run bound gives at least 16 per parity. The large-neighbor
    # result requires a 19-multiple on each parity. Thus each parity
    # can pay for at most two units of 23 among 23-multiples.
    assert 16+(19-1)+3*(23-1)>s and 19*23>s
    from itertools import product
    for size in range(1,5):
        for w in product([1,2],repeat=size):
            if max(sum(w[::2]),sum(w[1::2]))>2:
                continue
            a,b,c,d=1,0,0,1
            for digit in w:
                a,b,c,d=digit*a+18*c,digit*b+18*d,18*a,18*b
            assert a%23 and (a+b)%23 and (a-c)%23
    return True


def replay():
    data=Path(__file__).resolve().parents[2]/'.local/bf-dec14/pub120.jsonl'
    assert sha256(data.read_bytes()).hexdigest()=='ff89bee59bdd9e2cfdb5134f8ce9f65170f3a3423eb99f4108d0058a23d655a9'
    rows=list(map(json.loads,data.read_text().splitlines()))
    assert [x['b'] for x in rows]==list(range(2,121))
    total=Counter()
    for row in rows:
        b=row['b']
        for s,u,v,k in row['candidates']:
            total['all']+=1
            stats=Counter()
            unresolved=False
            for r in initial(b,s,u,v):
                if not next(refined(b,s,r,stats),None):
                    continue
                if b==114 and special_114(s,u,v):
                    total['prime']+=1
                    continue
                for k in (3,4):
                    ok,n=modes_exclude(s,r[2],r[3],b,k)
                    if ok:
                        total['Fourier']+=1
                        print('Fourier',b,s,k,n)
                        break
                else:
                    unresolved=True
                    print('Unresolved',b,s,u,v)
            if unresolved:
                total['unresolved']+=1
            if stats:
                print(b,s,dict(stats))
    print('Input candidates and surviving tuples',dict(total))
    assert total['all']==151 and not total['unresolved']


def main():
    assert __debug__
    if 'test' in os.getenv("BF_MOMENT"):
        test()
    if 'replay' in os.getenv("BF_MOMENT"):
        replay()
