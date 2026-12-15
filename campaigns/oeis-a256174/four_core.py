"""Cross-check all single-block cases at and above the chosen base."""
from cofactor import table,sole
from three_fast import test
import os
from time import monotonic


def main():
    assert __debug__
    low=int(os.environ['BF_FOURCORE'])
    h=int(os.getenv('BF_H','24'))
    start=monotonic()
    deadline=start+int(os.getenv('BF_SEC','180'))
    total=work=0
    for sign in (-1,1):
        tab=table(4,sign)
        assert len([p for p in tab if p%2])==22
        for p in sorted(tab):
            if p<low:continue
            if os.getenv('BF_OMIT61') and p==61:
                print('Omitting 61',flush=True)
                continue
            for side,w in tab[p]:
                assert sole(4,p,sign,side,w)
                visits=0
                for e in range(h,0,-1):
                    if monotonic()>deadline:raise TimeoutError('incomplete batch')
                    c,trail=test(p,e,sign,side,w,seconds=deadline-monotonic(),
                                 limiting=e==h,cofactor=4)
                    assert not trail and not c['limit'] and not c['prec'] and not c['front'],(p,e,side,w,trail)
                    visits+=c['nodes']
                    total+=1
                work+=visits
                print('Checked',sign,p,side,w,visits,round(monotonic()-start,3),flush=True)
    assert total
    print('Completed four core',low,h,total,work,round(monotonic()-start,3))
