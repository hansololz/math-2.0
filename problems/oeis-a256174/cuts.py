"""Solve the linear divisibility constraint at every cut for a fixed multiplier.

Discovery. Exhaustive only where a run finishes with no unclosed rows.
"""
from math import gcd,prod
from collections import Counter
from fractions import Fraction
from pathlib import Path
from time import monotonic
import os,json
import audit_sieve


def validate(row):
    B,s,lo,hi,pairs=row
    N=B*(B+1)
    f=audit_sieve.factors(B)
    f.update(audit_sieve.factors(B+1))
    es=dict(pairs)
    assert set(es)==set(f) and len(f)==len(pairs)
    assert 4<=lo<=hi<=2*B+2-2*s and max(p**e for p,e in f.items())<=s<B
    L=prod(Fraction(p)**z for p,z in es.items())
    assert L>1 and 0<12*(N*N*(L-1)**2/L-s*s)<1
    return f,es,L


def search(B,s,f,es,L,k,sign,allow,stop):
    N=B*(B+1)
    divisors=[prod(p**max(0,sign*es[p]+(2*j+1-k)*e) for p,e in f.items()) for j in range(k)]
    assert divisors[0]==1 and divisors[-1]==N**(k-1)*L**sign
    # W_i and N W_{i-1}, with W_0 = 1 and the initial pair (1,1)
    counts=[0]*(k+1)
    word=[]
    used=0
    goal=divisors[-1]

    def visit(i,x,y,left,right):
        nonlocal used
        counts[i]+=1
        used+=1
        if not used%1024 and monotonic()>stop: raise TimeoutError((B,s,k,i))
        if used>allow: return False
        if i==k-1:
            if x==goal and right==0 and N*y+sign*left*x==N*goal:
                raise RuntimeError(('Possible shorter word',B,s,k,sign,word+[left]))
            return True
        w=N*y
        g=gcd(x,divisors[i+1])
        if w%g: return True
        step=divisors[i+1]//g
        root=(-sign*(w//g)*pow(x//g,-1,step))%step
        if not root: root=step
        m=(k-i-1)//2
        hi=left-m
        if not i: hi=min(hi,s//2)
        if not m:
            if left%step!=root%step: return True
            root=left
        for r in range(root,hi+1,step):
            a=w+sign*r*x
            assert a%divisors[i+1]==0
            if i+1==k-1 and a!=goal: continue
            word.append(r)
            if not visit(i+1,a,N*x,right,left-r): return False
            word.pop()
        return True
    done=visit(0,1,1,s,s)
    return done,counts


def run(row,cap,stop,moment):
    B,s,lo,hi,pairs=row
    f,es,L=validate(row)
    t=(L-1)/(L+1)
    if 2*B*(B+1)*(3*t+t**3)>3*s:
        return 'growth',[]
    if moment and s<=moment:
        if next(audit_sieve.moment(B*(B+1),s,L),None) is None: return 'moment',[]
    status='cuts'
    data=[]
    for k in range(lo,hi+1):
        weights={}
        for sign in (1,-1):
            weights[sign]=prod(p**sum(max(0,sign*es[p]+(2*i+1-k)*e)
                               for i in range(1,(k+1)//2)) for p,e in f.items())
        items=[]
        for sign in sorted(weights,key=weights.get,reverse=True):
            done,counts=search(B,s,f,es,L,k,sign,cap,stop)
            items.append([sign,done,counts])
            if done: break
        if not done: status='pending'
        data.append([k,items])
    return status,data


def control():
    assert run([230,201,8,10,[[2,-2],[3,-6],[5,-5],[7,-2],[11,7],[23,1]]],
               100000,monotonic()+3,0)[0]=='cuts'
    # Exact non-pronic control for the forward and backward recurrences.
    for N,w in [(10,[2,5,5,2]),(12,[4,9,8,3]),(2730,[42,91,75,26])]:
        x=y=Fraction(1)
        for a in w:
            x,y=y+a*x/N,x
        assert x==y
        f=audit_sieve.factors(N)
        num=audit_sieve.factors(x.numerator)
        den=audit_sieve.factors(x.denominator)
        es={p:num.get(p,0)-den.get(p,0) for p in f}
        assert prod(Fraction(p)**e for p,e in es.items())==x
        for sign in (1,-1):
            u=v=1
            for j,r in enumerate(w if sign>0 else reversed(w),1):
                u,v=N*v+sign*r*u,N*u
                if j<len(w):
                    div=prod(p**max(0,sign*es[p]+(2*j+1-len(w))*e) for p,e in f.items())
                    assert u%div==0
            assert u==v==x**sign*N**len(w)


def main():
    assert __debug__
    start=monotonic()
    stop=start+float(os.getenv('BF_SEC','90'))
    cap=int(os.getenv('BF_CAP','30000'))
    moment=int(os.getenv('BF_USE_MOMENT','0'))
    label=os.environ['BF_CUTS']
    assert all(c.isalnum() or c=='-' for c in label)
    base=Path(__file__).parent
    rows=[json.loads(s) for s in (base/(label+'.jsonl')).read_text(encoding='utf-8-sig').splitlines()]
    control()
    print('Cut controls passed',len(rows),flush=True)
    out=base/(f'cuts-{label}-{cap}-{moment}.jsonl')
    fd=out.open('x',encoding='ascii') if os.getenv('BF_SAVE')=='1' else None
    try:
        st=Counter()
        worst=(0,)
        for row in rows:
            if monotonic()>stop: raise TimeoutError(('partial',row))
            status,data=run(row,cap,stop,moment)
            count=sum(sum(line[2]) for k,items in data for line in items)
            worst=max(worst,(count,row[:4]))
            st[status]+=1
            st['nodes']+=count
            if status=='pending' and st['pending']<=10:
                print('Unclosed',row,[k for k,items in data if not items[-1][1]],flush=True)
            if fd: fd.write(json.dumps([row,status,data],separators=(',',':'))+'\n')
        print('Completed cuts',label,st,worst,round(monotonic()-start,2),flush=True)
    finally:
        if fd: fd.close()
