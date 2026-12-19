"""Add the exact period 43 to the existing pure 59 calculation."""
from math import gcd
import json
from sys import argv

from period_bank import validate
from density_bank import prior,calc,controls
from check_density_bank import solve,sieve
from stream_records import HERE,records
from wide_records import prefix
from memory_guard import check_memory,GIB


def witness():
    e=2515865158
    x=int(json.loads((HERE/'adjacent-2515.json').read_text())['terms'][str(e)],16)
    y=prefix(59)[59]
    assert y==3757 and x>0 and x%72==21 and gcd(y,x)==17
    assert 59**43%e==1 and 59%e!=1 and all(43%j for j in range(2,7))


def update():
    check_memory(2*GIB)
    witness()
    periods=prior(59)|set(validate()[59])
    assert len(periods)==84266 and 43 not in periods
    controls()
    x=calc(periods|{43},4)
    v=-(-x.numerator*10**9//x.denominator)
    fresh={int(r['t']) for f in ('orders','bridge-orders') for r in records(f) if int(r['p'])==59}
    fresh.update(t for p,t,_,_ in json.loads((HERE/'prime-periods.json').read_text()) if p==59)
    assert fresh==periods
    fresh.add(43)
    check_memory(2*GIB)
    w=solve(fresh,sieve(max(fresh)))
    print('Base 59 with 43, per billion',v,w,flush=True)
    assert v==w==159194131
    return v


if __name__=='__main__':
    assert __debug__ and len(argv)==1
    update()
