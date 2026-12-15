"""Separate finite-exponent work at the exceptional prime 61.
A certificate for a signed exponent must include BOTH high strings.
Rows coded +0 or -0 mean an entire tail at e>=24, with that sign.
"""
import os
from time import monotonic
from four_cofactor import cases,verify
from cofactor import table,sole
from three_fast import test


def main():
    assert __debug__
    version=int(os.environ['BF_SIGN61'])
    assert version in [1,2]
    cutoff=24
    maxrow=int(os.getenv('BF_ROWSEC','10'))
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    selected=os.getenv('BF_LIST','').split()
    if not selected:
        selected=[f'{sg}{e}' for e in [0,*range(23,0,-1)] for sg in '+-']
    assert len(selected)==len(set(selected))
    failed=[]
    total=0
    for code in selected:
        sg=1 if code[0]=='+' else -1
        e=abs(int(code))
        assert 0<=e<cutoff and code==('+' if sg==1 else '-')+str(e)
        x=monotonic()
        cap=min(stop,x+maxrow)
        if cap<=x:raise TimeoutError('overall limit')
        rows=cases(4,sg)[61] if version==1 else table(4,sg)[61]
        assert len(rows)==2
        cost=0
        for kind,w in rows:
            if version==1:
                try:
                    v,_=verify(61,sg,kind,w,e,cutoff,cap,cofactor=4,rate=4000)
                except (TimeoutError,ArithmeticError) as exc:
                    print('Pending',code,kind,w,exc,flush=True)
                    failed.append(code)
                    break
            else:
                assert sole(4,61,sg,kind,w)
                c,trail=test(61,e or cutoff,sg,kind,w,seconds=cap-monotonic(),
                             limiting=(e==0),cofactor=4,nodes=100000000)
                if trail or c['limit'] or c['prec'] or c['front']:
                    print('Pending',code,kind,w,trail[:1],c,flush=True)
                    failed.append(code)
                    break
                v=c['nodes']
            cost+=v
        else:
            print('Excluded',code,cost,round(monotonic()-x,3),flush=True)
            total+=cost
    print('Record',version,len(selected),total,failed,round(monotonic()-start,3),flush=True)
    if failed: raise TimeoutError(('incomplete or insufficient',failed))
    print('Completed 61',version,selected,flush=True)
