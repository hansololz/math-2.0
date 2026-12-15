"""Try the unique-block test at 19 for explicitly selected exponent bands."""
from time import monotonic
import os
from four_cofactor import verify,cases,single
from cofactor import table,sole
from three_fast import test


def main():
    assert __debug__
    v=int(os.environ['BF_NINETEEN'])
    assert v in (1,2)
    h=int(os.getenv('BF_H','96'))
    assert 1<=h<=96
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','240'))
    codes=os.getenv('BF_LIST','+0 -0').split()
    for code in codes:
        e=abs(int(code))
        sg=1 if code[0]=='+' else -1
        assert 0<=e<h and code==('+' if sg==1 else '-')+str(e)
        spec=cases(4,sg)[19] if v==1 else table(4,sg)[19]
        assert len(spec)==4 and single(4,cases(4,sg)[19])
        for side,w in sorted(spec):
            if monotonic()>stop:raise TimeoutError('unfinished')
            print('Start',v,code,side,w,flush=True)
            if v==1:
                n,d=verify(19,sg,side,w,e,h,stop,cofactor=4,rate=4000)
            else:
                assert sole(4,19,sg,side,w)
                c,trail=test(19,e or h,sg,side,w,seconds=stop-monotonic(),
                            nodes=100000000,limiting=e==0,cofactor=4)
                assert not trail and not c['limit'] and not c['prec'] and not c['front'],(trail[:1],c)
                n,d=c['nodes'],c['depth']
            print('Closed',code,side,w,n,d,round(monotonic()-start,3),flush=True)
    print('Completed base 19',v,h,codes,flush=True)
