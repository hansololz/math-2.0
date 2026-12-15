"""Bounded pilot on spectra. Limits leave a row unresolved."""
from collections import Counter
from pathlib import Path
from time import monotonic
import json
import os

import audit_sieve as sieve
from probe import case


def rows(lo,hi):
    path=Path(__file__).with_name('box-201-300.jsonl')
    for b,pr,stats,cases in map(json.loads,path.read_text().splitlines()):
        if not lo<=b<=hi:
            continue
        f=sieve.factors(b*(b+1))
        assert pr==list(f)
        P=sum((p**e-1)*(1+(2*p*p>3*b+1)) for p,e in f.items())
        for s,z,opts in cases:
            es=dict(zip(pr,z))
            mi=max(4,1+max((abs(es[p])+e-1)//e for p,e in f.items()))
            ma=min(2*s-P,2*b+2-2*s)
            le=2*s**3-6*min(row[0] for row in opts)
            yield b,s,es,mi,ma,le,opts


def main():
    start=monotonic()
    stop=start+float(os.getenv('BF_SEC','180'))
    trial=float(os.getenv('BF_TRIAL','0.05'))
    hi=int(os.environ['BF_BATCH'])
    lo=int(os.getenv('BF_FROM',hi))
    cap=int(os.getenv('BF_CAP','16000'))
    path=Path(__file__).with_name(f'batch-{lo}-{hi}.jsonl')
    totals=Counter()
    with path.open('x',encoding='ascii') as out:
        for b,s,es,mi,ma,le,opts in rows(lo,hi):
            if monotonic()>stop:
                raise TimeoutError(('incomplete batch',b,s))
            fs=sieve.factors(b*(b+1))
            ps=[p for p in es if fs[p]<=2 and es[p]]
            ps.sort(key=lambda p: (ma*fs[p]-abs(es[p])<=2,-(ma*fs[p]-abs(es[p])) if
                    ma*fs[p]-abs(es[p])<=2 else p,p),reverse=True)
            results=[]
            status='pending'
            for p in ps[:1]:
                r=case(b,s,es,mi,ma,le,p,cap,min(stop,monotonic()+trial))
                if r=='charges':
                    status='charges'
                elif isinstance(r,list) and r[2] is None:
                    status='height'
                results.append([p,r])
                if status!='pending':
                    break
            out.write(json.dumps([b,s,list(es.values()),mi,ma,le,status,results],separators=(',',':'))+'\n')
            totals[status]+=1
            if totals.total()%200==0:
                out.flush()
                print('through',b,s,totals,round(monotonic()-start,2),flush=True)
    print('Pilot',lo,hi,totals,round(monotonic()-start,2),flush=True)
