"""Second prime count. Direct exponents via GMP instead of the Python
factorization of the powers. A separate CRT calculation and sieve.
Use pilot/write/check UTC, optionally with --wide.
"""
from csv import DictReader
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic
import ctypes as ct

from memory_guard import GIB,check_memory
from stream_records import HERE,WORK

wide='--wide' in argv
d,e,H,S=(104,315,36001,1300) if wide else (190,99,27721,1118)
name='ap-large-wide.csv' if wide else 'ap-large.csv'
factors=(2,13) if wide else (5,19)


def odd_primes(n):
    sieve=bytearray([1])*(n//2+1)
    for j in range(1,(isqrt(n)+1)//2+1):
        if sieve[j]:
            p=2*j+1
            k=p*p//2
            if k<len(sieve):
                sieve[k::p]=bytes(1+(len(sieve)-1-k)//p)
    return [2]+[2*i+1 for i in range(1,len(sieve)) if sieve[i]]


def verify_one(row,primes,kernel,guard):
    l,h,last,stop=(int(row[k]) for k in ('low','high','last_r','last_t'))
    end=l*S//1000
    assert l<=h<stop<=end and last<primes[-1]**2
    bound=isqrt(end)//(d//2)+1
    assert 19<bound<=last and last-bound<2000000
    marked=bytearray(last-bound+1)
    # Sieve the entire interval of possible r, including both endpoints.
    for p in primes:
        if p*p>last:
            break
        j=-bound%p
        if j<len(marked):
            marked[j::p]=b'\x01'*((last-bound-j)//p+1)
    assert marked[-1]==0
    seen=set()
    digest=sha256()
    for i,composite in enumerate(marked):
        if composite:
            continue
        r=bound+i
        D=d//2*r
        assert D*D>end
        step=2*D*e
        # t=1 mod D. Solve 2t=1 mod e by shifting the allowed
        # residue 1 or 1+D modulo 2D.
        a=1+D if wide else 1
        b=a+2*D*(((e+1)//2-a)*pow(2*D,-1,e)%e)
        first=h+2+(b-h-2)%step
        top=end if r<last else stop
        assert (first-1)%D==(2*first-1)%e==0 and step%D==0
        while first<=top:
            guard()
            n=min(250000,(top-first)//step+1)
            keep=bytearray([1])*n
            for p in primes:
                if p>min(5000,2*n+50):
                    break
                if step%p!=0:
                    j=(-first*pow(step,-1,p))%p
                    if j<n:
                        keep[j::p]=bytes(1+(n-j-1)//p)
            params=b''.join(v.to_bytes(16,'little') for v in (first,step,*factors,r))
            count=kernel(params,(ct.c_ubyte*n).from_buffer(keep),n)
            assert count==keep.count(1)
            for j,ok in enumerate(keep):
                if ok:
                    t=first+step*j
                    assert h<t<=end and (t-1)%D==0 and (2*t-1)%e==0
                    if t not in seen:
                        seen.add(t)
                        digest.update(t.to_bytes(14,'little')+r.to_bytes(8,'little'))
            first+=step*n
    assert len(seen)==H and stop in seen and digest.hexdigest()==row['sha256']


def run(mode,until):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    start=monotonic()
    src=(HERE if mode=='check' else WORK)/name
    with src.open('r',encoding='ascii') as f:
        rows=list(DictReader(f))
    assert rows
    kernel=ct.CDLL(str(WORK/'ap_orders.dll')).check_orders
    kernel.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_uint]
    kernel.restype=ct.c_uint
    primes=odd_primes(16000000)
    low=10**13
    for i,row in enumerate(rows):
        guard()
        assert int(row['low'])==low
        low=int(row['high'])+1
        if mode=='pilot' and i not in (0,len(rows)//2,len(rows)-1):
            continue
        verify_one(row,primes,kernel,guard)
        if i%10==0 or mode=='pilot':
            print('Verified band',i+1,'of',len(rows),round(monotonic()-start,2),flush=True)
    if mode=='pilot':
        return
    assert low==10**32+1
    if mode=='write':
        dst=HERE/name
        if not dst.exists():
            with dst.open('xb') as f:
                f.write(src.read_bytes())
        assert dst.read_text(encoding='ascii')==src.read_text(encoding='ascii')
    print('Done',len(rows)*H,'prime certificates',round(monotonic()-start,2),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('pilot','write','check') and argv[3:] in ([],['--wide'])
    run(argv[1],datetime.fromisoformat(argv[2]))
