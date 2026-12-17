"""Additional sufficient exclusions for jointly large 59,101 exponents.
Only use the fixed divisor 59^3*101^2, and primes above the earlier
root search limit to make the conditional estimate independent.
"""
from math import isqrt
from sys import argv
import json

from masks import masks,SMALL
from memory_guard import GIB,check_memory
from stream_records import HERE,WORK

MAX=400000
N=59**3*101**2
H=60


def generate():
    check_memory(GIB)
    x=int(json.loads((HERE/'pair101-records.json').read_text())['terms'][str(N)],16)
    mask=sum(1<<i for i,p in enumerate(SMALL) if x%p==0)
    flags=masks(500)
    top=H*MAX+1
    sieve=bytearray([1])*(top+1)
    for p in range(2,isqrt(top)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((top-p*p)//p+1)
    rows=[]
    for q in range(5001,MAX+1,2):
        if not sieve[q]:
            continue
        for h in (2,4,6,10,12,20,30,60):
            ell=h*q+1
            if not sieve[ell]:
                continue
            a,b=pow(59,q,ell),pow(101,q,ell)
            if not any(pow(a,i,ell)*pow(b,j,ell)%ell==1
                       for i in range(1,h,2) for j in range(0,h,2)):
                continue
            for e in (ell,2*ell):
                match=flags[e]&mask
                if match:
                    rows.append((q,h,e,SMALL[(match&-match).bit_length()-1]))
                    break
    print('Rows',len(rows),'primes',len({r[0] for r in rows}),flush=True)
    return 'q,h,e,z\n'+''.join(','.join(map(str,r))+'\n' for r in rows)


if __name__=='__main__':
    assert __debug__ and not argv[1:]
    result=generate()
    dest=WORK/'more101.csv'
    if not dest.exists():
        with dest.open('x',encoding='ascii',newline='') as f:
            f.write(result)
    assert dest.read_text()==result
