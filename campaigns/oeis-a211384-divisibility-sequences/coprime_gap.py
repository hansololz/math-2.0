"""A point where even unrestricted proper crossed divisors cannot help.

Create the certificate with --write using the completed 200M replay.
Without arguments, check the arithmetic in the certificate. With a UTC
deadline independently regenerate the large prime square in its own
100000-entry block, comparing all input and output hashes.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt,lcm
from pathlib import Path
from sys import argv
import json

from memory_guard import check_memory
from gap_bound import neighbors
from check_records import records
from wide import B,CACHE,WORK,DATA,convert,wide_lib,value,reblock

N=380_273_043
PATH=Path(__file__).with_name('gap-coprime.json')
KEYS=('C','D','U','h','v','k','l','gap')


def pair(deadline=None):
    rows=records('verification')+records('wide')
    lib=wide_lib()
    n=13789**2
    i=(n-1)//B
    sparse=int(json.loads((WORK/f'sparse-{i}.json').read_text())[str(n)],16)
    if deadline is not None:
        from stream import Operands

        def guard():
            check_memory()
            if datetime.now(timezone.utc)>=deadline:
                raise TimeoutError

        z=Operands(2000,guard)
        z.prepare(i)
        seed=bytes.fromhex(z.old[i-1]['last'])
        raw,row=reblock(lib,i,z.views,z.s,seed,0,int(rows[i]['bytes']))
        assert row['sha256']==rows[i]['sha256'] and value(raw,n)==sparse

    def term(u):
        if u==n:
            return sparse
        j=(u-1)//B
        check_memory(3 * int(rows[j]['bytes']))
        if j<500:
            buf=(CACHE/f'{j:05}.bin').read_bytes()
        else:
            packed=bytearray((DATA/f'{j:05}.dif').read_bytes())
            buf=convert(lib,packed,bytearray(int(rows[j]['bytes'])),False)
        assert sha256(buf).hexdigest()==rows[j]['sha256']
        return value(buf,u)

    return (lcm(*(term(N//q) for q in (3,283,447907))),
            lcm(term(n),term(2*13789)))


def main():
    if not __debug__:
        raise ValueError
    assert 3*283*447907==N==2*13789**2+1
    for p in (2,3,283,447907,13789):
        assert all(p%d for d in range(2,isqrt(p)+1))
    assert 226000000<N<451853159
    if argv[1:]==['--write']:
        c,d=pair()
        u=1<<21528
        parts=(c,d,u,*neighbors(c,d,u//d))
        if not PATH.exists():
            with PATH.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(dict(zip(KEYS,map(hex,parts))),indent=2)+'\n')
        assert parts==tuple(int(json.loads(PATH.read_text())[k],16) for k in KEYS)
    row=json.loads(PATH.read_text())
    c,d,u,h,v,k,r,g=(int(row[j],16) for j in KEYS)
    if len(argv)>1 and argv[1]!='--write':
        assert (c,d)==pair(datetime.fromisoformat(argv[1]))
    assert c>1 and d>1 and gcd(c,d)==1 and u==2**21528
    assert min(h,r)>=0 and min(k,v)>0
    assert k*v-r*h==1 and c*h<=d*v and r*d<=u<(r+v)*d
    assert k*c-r*d==g>=2**1478
    print('Index',N,'coprime moduli, bits',c.bit_length(),d.bit_length(),
          'gap lower bound bits',g.bit_length())


if __name__=='__main__':
    main()
