"""Independent verifier for finite.md, with exact arithmetic and no pilot imports."""
import os
from collections import Counter
from time import monotonic

import audit_sieve as sieve
import audit_words as words
from audit_cost import costs


def verify(B,s,es,mn,mx,rows,stop):
    p={175:5,195:7}.get(B,max(es))
    N=B*(B+1)
    fs=sieve.factors(N)
    level=2*s**3-6*min(a[0] for a in rows)
    c=costs(B,s,es,mn,mx,fs,level,p)
    if not c:
        return 'charges'
    fee,internal,req=c
    start=monotonic()
    A=words.Alphabet(p,fs[p],N,s)
    tab,counts=words.tables(A,s,abs(es[p]),mn,mx,level,fee,internal,stop)
    ans,stats=words.exclude(A,tab,B,s,es,mn,mx,level,fee,internal,stop)
    print('height',B,s,p,es[p],mn,mx,level,len(tab),dict(stats),round(monotonic()-start,2),flush=True)
    if ans is not None:
        raise ValueError(('unresolved prefix',B,s,es,ans))
    return 'height'


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    lo=int(os.getenv('BF_FROM','2'))
    hi=int(os.environ['BF_VERIFY_RANGE'])
    assert 2<=lo<=hi
    if os.getenv('BF_DIRECT'):
        words.controls()
        words.height_controls()
    checked=Counter()
    for B,s,u,v,es,mn,mx,rows in sieve.coarse(lo,hi,stop,True):
        if B==104:
            sieve.special(B,s,u,v,rows)
            checked['104']+=1
        else:
            checked[verify(B,s,es,mn,mx,rows,stop)]+=1
    print('Completed',lo,hi,dict(checked),'seconds',round(monotonic()-start,2),flush=True)
