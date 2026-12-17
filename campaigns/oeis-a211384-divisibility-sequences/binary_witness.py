"""Audit binary exponents 37, 41, 53, 67 and 73 against the paired prefix.

Use after special_records.py. With a UTC cutoff regenerate the selected
blocks and compare, optionally adding --write for a first export.
Without arguments check the archived integers and divisor arithmetic.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from hashlib import sha256
from itertools import combinations
from math import gcd,isqrt,prod
from sys import argv
import json

from memory_guard import check_memory,GIB
from stream_records import HERE,WORK,B,records,lines
from twin import Lower,OUT,LEDGER,MAX
from wide import reblock,value
from wide_records import prefix

FILE=HERE/'binary.json'
R=616318177
FACTORS={37:(223,R),41:(13367,164511353),53:(6361,69431,20394401),
         67:(193707721,761838257287),73:(439,2298041,9361973132609)}


def divisors(top):
    result={}
    for k,ps in FACTORS.items():
        assert len(set(ps))==len(ps) and prod(ps)==2**k-1
        for p in ps:
            assert p>1 and all(p%i for i in range(2,isqrt(p)+1))
        ds={prod(g) for i in range(1,len(ps)+1) for g in combinations(ps,i)}
        result[k]=sorted(d for d in ds if d<=top)
    return result


def reconstruct(until,top,needed):
    def guard():
        check_memory(3*GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    rows=sum((records(name) for name in
              ('verification','wide','wide-extra','stream','twin')),[])
    assert len(rows)*B==top
    front=list(lines(LEDGER))
    twin=[row for row,_ in lines(OUT)]
    z=Lower(top//B,guard,extra_rows=front,library='wide1074.dll')
    result={}
    with ThreadPoolExecutor(1) as pool:
        for i in sorted({(n-1)//B for n in needed}):
            guard()
            if i<500:
                buf=z.raw[i]
            else:
                view=z.ready(i,pool)
                seed=bytes.fromhex((z.old[i-1] if i<=MAX else twin[i-MAX-1])['last'])
                if 'seed' in rows[i]:
                    assert sha256(seed).hexdigest()==rows[i]['seed']
                buf,row=reblock(z.lib,i,view.views,z.s,seed,1,int(rows[i]['bytes']))
                assert row['sha256']==rows[i]['sha256']
                del view
            for n in needed:
                if (n-1)//B==i:
                    result[n]=value(buf,n)
            print('Checked operand block',i,flush=True)
            del buf
    return {str(n):hex(result[n]) for n in sorted(needed)}


def main():
    rep=json.loads((HERE/'special.json').read_text())
    top=rep['end']
    a={int(k):int(v,16) for k,v in rep['values'].items()}
    assert 2**29<R<=top and a[2**29]%79==a[R]%79==0
    assert gcd(a[2**29],a[R])==79
    ds=divisors(top)
    needed={n for v in ds.values() for n in v}|{2**23}
    if len(argv)>1:
        data=reconstruct(datetime.fromisoformat(argv[1]),top,needed)
        if '--write' in argv and not FILE.exists():
            with FILE.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(data,indent=2)+'\n')
        assert json.loads(FILE.read_text())==data
    other={int(k):int(v,16) for k,v in json.loads(FILE.read_text()).items()}
    assert set(other)==needed and other[R]==a[R]
    assert other[2**23]%79==0 and a[2**29]%other[2**23]==0
    assert other[441650591]%3==0 and prefix(2)[2]==3
    assert (2**53-1)%441650591==0
    assert gcd(a[2**29],other[441650591])==150
    j=top.bit_length()-1
    assert j in (29,30)
    assert ds[41]==[13367,164511353]
    assert all(gcd(a[2**j],other[d])==1 for d in ds[41])
    assert (2**41-1)>2**(j+1)-1
    print('No crossed divisor pair at exponent 41 through',2**(j+1)-1)
    if j==30:
        assert 439*2298041==1008839999 and (2**73-1)%1008839999==0
        assert gcd(a[2**30],other[1008839999])==5
        print('All positive multiples of 73 excluded')
    for k,divs in ds.items():
        print(k,'power',j,'divisor gcds',[(d,gcd(a[2**j],other[d])) for d in divs])
    periods={(int(row['j']),int(row['t'])) for f in ('families','orders')
             for row in records(f) if int(row['p'])==2}
    assert all(any(k>=b and k%t==0 for b,t in periods)
               for k in range(30,41) if k not in (31,37))
    assert all((2**31-1)%d for d in range(2,isqrt(2**31-1)+1))
    print('All binary exponents from 30 through 40 accounted for, plus multiples of 37 and 53.')


if __name__=='__main__':
    if not __debug__ or argv[2:] not in ([],['--write']):
        raise ValueError('Use assertions and optionally a UTC deadline and --write')
    main()
