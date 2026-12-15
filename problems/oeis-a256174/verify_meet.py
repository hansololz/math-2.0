"""Audit bounded-length multiplier rows and cross-check both enumeration files.
Use fresh outputs of hash_meet.py and meet.py. Aborts on any incomplete row.
"""
from pathlib import Path
from math import prod
import json,os
from time import monotonic
from collections import Counter
from hashlib import sha256
import audit_sieve
from five_cuts import independent, five
from band_cuda import Device


def admissible(row,K):
    b,s,lo,hi,items=row
    n=b*(b+1)
    f=audit_sieve.factors(n)
    assert [p for p,z in items]==sorted(f)
    z=dict(items)
    w={p:1+int(2*p**(e+1)>3*b+1) for p,e in f.items()}
    fees=sum((p**e-1)*w[p] for p,e in f.items())
    assert lo==max([4]+[w[p]+(abs(z[p])+e-1)//e for p,e in f.items()])
    assert hi==min(K,2*b+2-2*s,2*s-fees)
    assert max(p**e for p,e in f.items())<=s<b and lo<=hi
    u=prod(p**max(j,0) for p,j in items)
    v=prod(p**max(-j,0) for p,j in items)
    assert u>v and 0<12*((n*(u-v))**2-u*v*s*s)<u*v
    # Energy growth bound from the norm of the product.
    return 2*n*(3*(u-v)*(u+v)**2+(u-v)**3)<=3*s*(u+v)**3


def get_rows(file,K,lower,upper):
    seen=set()
    result=[]
    for line in file.read_text(encoding='utf-8-sig').splitlines():
        row=json.loads(line)
        b,s,lo,hi,z=row
        key=(b,s,tuple(tuple(i) for i in z))
        assert lower<=b<=upper and key not in seen
        seen.add(key)
        if admissible(row,K): result.append(row)
    print('File',file.name,len(seen),len(result),sha256(file.read_bytes()).hexdigest(),flush=True)
    return sorted(result)


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    upper=int(os.environ['BF_VERIFY_MEET'])
    lower=int(os.getenv('BF_FROM','220'))
    width=int(os.getenv('BF_K','12'))
    target=int(os.getenv('BF_TARGET','10'))
    assert 4<=target<=width
    label=f'{width}-{lower}-{upper}'
    base=Path(__file__).parent
    rows=get_rows(base/('hash-'+label+'.jsonl'),width,lower,upper)
    other=base/('meet-'+label+'.jsonl')
    if os.getenv('BF_HASH_ONLY')!='1':
        assert rows==get_rows(other,width,lower,upper)
    signs={230:1,260:-1,350:-1,3477:-1,5796:1,6440:-1,7644:-1,
           17654:-1,22814:1,25640:-1,30855:1,66065:-1}
    dev=None
    hist=Counter()
    heavy=os.getenv('BF_STRATEGY','gpu')
    assert heavy in ('gpu','cpu')
    save=os.getenv('BF_SAVE')=='1'
    path=base/f'verified-{label}-{target}-{heavy}.jsonl'
    fd=path.open('x',encoding='ascii') if save else None
    try:
        for b,s,lo,hi,z in rows:
            hi=min(target,hi)
            if lo>hi: continue
            es=dict(z)
            f=audit_sieve.factors(b*(b+1))
            for k in range(lo,hi+1):
                def score(t):
                    return prod(p**sum(max(0,t*es[p]+(2*i+1-k)*e) for i in range(1,k//2+1))
                                for p,e in f.items())
                sign=signs.get(b,1 if score(1)>=score(-1) else -1)
                hard=b in (7644,30855) and k==10 and heavy=='gpu'
                words=None
                if hard:
                    if dev is None: dev=Device()
                    words=five(dev,b,s,k,es,sign,stop,125000)
                counts,_=independent(b,s,k,es,sign,stop,words=words)
                hist[k]+=1
                print('Closed',b,s,k,sign,counts,round(monotonic()-start,2),flush=True)
                if fd:fd.write(json.dumps([b,s,k,sign,counts],separators=(',',':'))+'\n')
        print('Completed bounded check',label,target,sorted(hist.items()),round(monotonic()-start,2),flush=True)
    finally:
        if fd:fd.close()
        if dev is not None:dev.close()
