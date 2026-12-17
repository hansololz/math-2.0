"""Large finite prime counts by partial factorization of t-1.
All arithmetic is integer. Only the verified orders are used to certify t.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic

from sympy import nextprime

from memory_guard import GIB,check_memory
from stream_records import HERE,WORK

WIDE='--wide' in argv
H=36001 if WIDE else 27721
SCALE=1300 if WIDE else 1118
D,E=(52,315) if WIDE else (95,99)
TOP=10**32
L=10**13
OUT=WORK/('ap-large-wide.csv' if WIDE else 'ap-large.csv')


def trial_primes(limit):
    f=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if f[p]:
            f[p*p::p]=bytes((limit-p*p)//p+1)
    return [i for i in range(2,limit+1) if f[i]]


def bands():
    low=L
    while low<=TOP:
        high=min((124 if WIDE else 109)*low//100,TOP)
        yield low,high
        low=high+1


def possible(r,high,end,primes):
    # 2*D*r*v = -1 mod E. Pick v odd for D=52, even for D=95.
    d=D*r
    v=high//d+1
    a=-pow(2*d,-1,E)%E
    if a%2!=int(WIDE):
        a+=E
    v+=(a-v)%(2*E)
    while d*v+1<=end:
        n=min(65536,((end-1)//d-v)//(2*E)+1)
        a=1+d*v
        step=2*E*d
        active=bytearray([1])*n
        for p in primes:
            if p>min(20000,n+100):
                break
            if step%p:
                j=(-a*pow(step,-1,p))%p
                if j<n:
                    active[j::p]=bytes((n-1-j)//p+1)
        for j,b in enumerate(active):
            if b:
                yield a+step*j,v+2*E*j
        v+=2*E*n


def band(low,high,primes,guard):
    end=SCALE*low//1000
    r=isqrt(end)//D
    got=set()
    digest=sha256()
    while len(got)<H:
        guard()
        r=int(nextprime(r))
        assert r>19 and r<primes[-1]**2 and r*D>isqrt(end)
        for p in primes:
            if p*p>r:
                break
            assert r%p
        for t,v in possible(r,high,end,primes):
            if t in got:
                continue
            # g=2^v and a=2^(rv). Filter first, then check three factors.
            g=pow(2,v,t)
            a=pow(g,r,t)
            if pow(a,D,t)!=1 or gcd(pow(a,26 if WIDE else 19,t)-1,t)!=1:
                continue
            if gcd(pow(a,4 if WIDE else 5,t)-1,t)!=1 or gcd(pow(g,D,t)-1,t)!=1:
                continue
            assert high<t<=end and t==1+D*r*v and (2*t-1)%E==0 and (t-1)%D==0
            got.add(t)
            digest.update(t.to_bytes(14,'little')+r.to_bytes(8,'little'))
            if len(got)==H:
                return f'{low},{high},{r},{t},{digest.hexdigest()}\n'
        assert r<end//D


def main(mode,until):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    start=monotonic()
    primes=trial_primes(16000000 if WIDE else 12000000)
    plans=list(bands())
    if mode=='pilot':
        for i in [0,5,100,len(plans)//2,len(plans)-2,len(plans)-1]:
            s=monotonic()
            print(i,band(*plans[i],primes,guard).strip(),round(monotonic()-s,3),flush=True)
        return
    assert mode in ('resume','check')
    src=OUT if mode=='resume' else HERE/OUT.name
    if not src.exists():
        assert mode=='resume'
        src.write_bytes(b'low,high,last_r,last_t,sha256\n')
    data=src.read_text(encoding='ascii')
    assert data.endswith('\n')
    done=data.splitlines(keepends=True)[1:]
    assert len(done)<=len(plans)
    for i,(low,high) in enumerate(plans):
        if i<len(done):
            assert done[i].startswith(f'{low},{high},')
            if mode=='resume':
                continue
        value=band(low,high,primes,guard)
        if mode=='resume':
            with OUT.open('a',encoding='ascii',newline='') as f:
                f.write(value)
        else:
            assert done[i]==value
        if i%5==0:
            print('Through',i+1,high,round(monotonic()-start,2),flush=True)
    print('Done',len(plans),'bands',round(monotonic()-start,2),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[3:] in ([],['--wide'])
    main(argv[1],datetime.fromisoformat(argv[2]))
