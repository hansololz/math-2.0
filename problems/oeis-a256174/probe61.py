"""Independent fixed-end diagnostic, with an assumed opposite-factor charge."""
from time import monotonic
from os import environ
from three_fast import test
from cofactor import table, sole


def main():
    assert __debug__
    cap = int(environ.get('BF_SEC', '45'))
    assumed = int(environ['BF_PROBE61'])
    assert 1 <= assumed <= 35
    P = 32651873621
    assert P*385 == 4*61**7+1 and P%61
    prices=((2,49),(3,60),(5,78),(8,99),(16,155),(32,265),(64,385))
    if environ.get("BF_EXTRA61")!="1":prices=()
    start=monotonic()
    rows=table(4,1)[61]
    assert len(rows)==2
    for kind,w in sorted(rows, reverse=True):
        assert sole(4,61,1,kind,w)
        c,tr=test(61,7,1,kind,w,seconds=cap+start-monotonic(),nodes=2*10**9,
                  trace=True,cofactor=4,reserve=(P,assumed,*prices))
        assert not tr and not c['limit'] and not c['prec'] and not c['front'], 'partial only'
    print('Fixed-end complete for assumed charge', assumed)
