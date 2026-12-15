"""Audit cached GPU survivors with exact ellipsoids and rational intervals."""
from pathlib import Path
import os
from time import monotonic
import json
import audit_sieve as sieve

def main():
    lo=int(os.getenv('BF_FROM','201'))
    hi=int(os.environ['BF_CHECK_BOX'])
    f=Path(__file__).with_name('box-201-300.jsonl')
    cache={b:cases for b,pr,stats,cases in map(json.loads,f.read_text().splitlines())}
    assert __debug__ and 201<=lo<=hi<=300
    start=monotonic()
    end=start+int(os.getenv('BF_SEC','900'))
    n=0
    for b in range(lo,hi+1):
        t=monotonic()
        rows=[]
        assert t<end
        if b in cache and cache[b]:
            print('checking',b,round(t-start,2),flush=True)
        for B,s,u,v,es,mi,ma,options in sieve.coarse(b,b,end):
            assert B==b
            op=sorted([list(o[:3]) for o in options if 2*o[1]<s])
            if op:rows.append([s,list(es.values()),op])
        assert sorted(rows)==sorted(cache.get(b,[])),(b,len(rows),len(cache.get(b,[])))
        n+=len(rows)
        if rows or b==hi or monotonic()-t>1:
            print('matched',b,len(rows),round(monotonic()-t,2),flush=True)
    print('All survivors matched',lo,hi,n,round(monotonic()-start,2),flush=True)
