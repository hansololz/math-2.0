"""Find the expensive residual cases after the all-length multiplier screen."""
import os
import json
from collections import Counter
from pathlib import Path
from time import monotonic

from audit_cost import costs
from audit_sieve import coarse, factors
from audit_words import Alphabet,tables,exclude


def case(B,s,es,mi,ma,level,p,cap,stop):
    N=B*(B+1)
    f=factors(N)
    c=costs(B,s,es,mi,ma,f,level,p)
    if not c:
        return 'charges'
    fee,rmin,need=c
    if f[p]>2 or not es[p]:
        return 'not applicable'
    A=Alphabet(p,f[p],N,s)
    try:
        tab,ct=tables(A,s,abs(es[p]),mi,ma,level,fee,rmin,stop,cap)
        ans,st=exclude(A,tab,B,s,es,mi,ma,level,fee,rmin,stop)
        return [len(tab),dict(st),ans]
    except (TimeoutError,OverflowError) as err:
        return str(err)


def inspect(lo,hi,stop):
    save=os.getenv('BF_SAVE')=='1'
    path=Path(__file__).with_name(f'probe-{lo}-{hi}.jsonl')
    if save and path.exists():
        raise FileExistsError(path)
    totals=Counter()
    t=monotonic()
    for B in range(lo,hi+1):
        result=[]
        cnt=0
        fs=factors(B*(B+1))
        for b,s,u,v,es,mi,ma,rows in coarse(B,B,stop):
            cnt+=1
            le=2*s**3-6*min(r[0] for r in rows)
            c=costs(b,s,es,mi,ma,fs,le,max(fs))
            if not c:
                continue
            result.append([s,list(es.values()),mi,ma,le,list(c[2].values()),[r[:3] for r in rows]])
        totals['pending']+=cnt
        totals['cost']+=len(result)
        if save:
            with path.open('a',encoding='ascii') as out:
                out.write(json.dumps([B,list(fs),cnt,result],separators=(',',':'))+'\n')
        if cnt or B%10==0 or B==hi:
            print(B,cnt,len(result),round(monotonic()-t,2),flush=True)
        if not save:
            for s,z,mi,ma,le,fee,rows in result:
                print('row',B,s,dict(zip(fs,z)),mi,ma,le,sum(fee),len(rows),flush=True)
                if os.getenv('BF_PEEK'):
                    pcts=list(map(int,os.getenv('BF_PEEK').split(',')))
                    for p in pcts:
                        if p in fs:
                            ts=monotonic()
                            test=case(B,s,dict(zip(fs,z)),mi,ma,le,p,
                               int(os.getenv('BF_CAP','30000')),min(stop,ts+float(os.getenv('BF_TRIAL','1'))))
                            print('trial',p,test,round(monotonic()-ts,3),flush=True)
    print('Complete scout',lo,hi,totals,flush=True)


def main():
    assert __debug__
    inspect(int(os.getenv('BF_FROM','201')),int(os.environ['BF_SCOUT']),
            monotonic()+int(os.getenv('BF_SEC','600')))
