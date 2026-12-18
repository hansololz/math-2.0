"""Independent verifier for ap_record.py prime lists and analytic constants.
The compact ledger is a digest of the lists, not a standalone proof.
Run write/check UTC after reconstructing the witnesses. Run constants
with an optional path to the authors' table, or ledger for structure only.
"""
import ctypes as ct
from csv import DictReader
from datetime import datetime,timezone
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import factorial,gcd,isqrt
from pathlib import Path
from sys import argv
from time import monotonic

from memory_guard import GIB,check_memory
from stream_records import HERE,WORK
from wide_records import prefix

HIGHER='--higher' in argv
H=123137 if HIGHER else 90721
K=63293 if HIGHER else 46631
M=10**165 if HIGHER else 10**96
COUNT=3243 if HIGHER else 1795
TAG='higher' if HIGHER else 'record'
NAME=f'ap-{TAG}.csv'


def constants(table=None):
    a=prefix(4096 if HIGHER else 315)
    if HIGHER:
        assert (a[324],a[185])==(36940800,861952)
        assert gcd(a[324],a[185])==H-1
        assert gcd(a[512],a[495])==181440 and gcd(a[4096],a[315])==453600
        b,q,phi,c=14338,14985,7776,F(27033,10**7)
        assert gcd(b,q)==1 and q%2 and b%2==0
        assert (b+q-1)%162==0 and 2*q%162==0 and (2*b-1)%185==q%185==0
        lower,upper,exponent=379,381,1456
        gaps=(13,10,22,9,15)
    else:
        assert (a[128],a[315])==(90720,29484000)
        assert gcd(a[128],a[315])==H-1
        b,q,phi,c=18113,20160,4608,F(2639,10**6)
        assert gcd(b,q)==1 and (2*b-2)%128==(2*b-1)%315==0
        assert 2*q%128==2*q%315==0
        lower,upper,exponent=221,222,1418
        gaps=(12,9,22,8,15)
    assert sum(gcd(i,q)==1 for i in range(q))==phi
    if table is not None:
        data=Path(table).read_bytes()
        assert sha256(data).hexdigest()=='ce5d67887f3e95a4b76b5cfcf9037187c0399357d6848a2f24e65cadf03f443c'
        rows=data.decode('ascii').splitlines()
        assert rows[0].split()[5]=='c_theta'
        item,=[r.split() for r in rows if r.split()[0]==str(q)]
        assert F(item[5])<=c
        print('Theta table',item[5])
    assert sum(F(2,3)**i/factorial(i) for i in range(6))>F(1000,514)
    assert (514*H+999)//1000==K
    e=sum(F(1,factorial(i)) for i in range(8))
    assert (e+F(9,8*factorial(8)))**lower<M and e**upper>F(1118,1000)*M
    delta=F(118,1000*phi)-F(2118,1000)*c/lower
    assert M*delta/upper>M//10**10>K
    print('Lower bound at analytic threshold',int(M*delta/upper))
    assert 2236**exponent<1000**exponent*H**100
    for (p,r,n),m in zip(((5,7,2),(7,13,2),(13,5,3),(17,73,3),(19,11,3)),gaps,strict=True):
        assert a[p] in (r,r*r) and 2236**n<=p*1000**n and r**(m-1)<H**n<=r**m
        print('p, r, steps, multiplier, difference',p,r,n,H**n,m)


@lru_cache(None)
def prime(r):
    assert r>7 and r%2==1
    assert all(r%j for j in range(3,isqrt(r)+1,2))
    return True


def raw_band(i):
    return (WORK/f'ap-{TAG}'/f'{i:04}.bin').read_bytes()


def verify(i,l,h,order):
    small=l<10**21
    w=12 if small else (72 if HIGHER else 40)
    raw=raw_band(i)
    d,e=((512,495) if small else (4096,315)) if HIGHER else (128,315)
    assert len(raw)==K*(w+4)
    batch=bytearray()
    prev=h
    cap=1118*l//1000
    for pos in range(0,len(raw),w+4):
        enc=raw[pos:pos+w]
        t=int.from_bytes(enc,'little')
        r=int.from_bytes(raw[pos+w:pos+w+4],'little')
        assert prev<t<=cap and (2*t-2)%d==0 and (2*t-1)%e==0
        if small:
            assert prime(r) and (d//2*r)**2>t and (t-1)%r==0
            assert pow(3,(t-1)//2,t)==t-1 and gcd(pow(3,(t-1)//r,t)-1,t)==1
        else:
            assert r==1 and ((t-1)&(1-t))**2>t
            batch.extend(enc)
        prev=t
    if not small:
        assert len(batch)==w*K
        flags=(ct.c_ubyte*K)()
        assert order(bytes(batch),w,K,1,flags)==K and bytes(flags)==b'\x01'*K
        assert pow(3,(prev-1)//2,prev)==prev-1
    return sha256(raw).hexdigest()


def run(mode,until,stop=COUNT):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    start=monotonic()
    f=ct.CDLL(str(WORK/'ap_proth.dll')).proth_test
    f.argtypes=[ct.c_char_p,ct.c_uint,ct.c_uint,ct.c_uint,ct.c_void_p]
    f.restype=ct.c_uint
    data=['low,high,sha256\n']
    scratch=WORK/f'checked-{TAG}.csv'
    cached=[]
    if mode=='stage':
        assert 0<stop<=COUNT
        if scratch.exists():
            saved=scratch.read_text(encoding='ascii')
            assert saved.startswith(data[0]) and saved.endswith('\n')
            cached=saved.splitlines(keepends=True)[1:]
            assert len(cached)<=stop
        else:
            with scratch.open('xb') as out:
                out.write(data[0].encode('ascii'))
    l=10**13
    i=0
    while l<=M:
        guard()
        if i==stop:
            assert mode=='stage' and stop<COUNT
            print('Paused',i,'verified intervals',round(monotonic()-start,2),flush=True)
            return
        cap=10**21-1 if l<10**21 else 10**96 if l<=10**96 else M
        scale=1090 if l<10**22 else 1110 if l<10**23 else 1116
        h=min(l*scale//1000,cap)
        assert l<=h and 1000*h<1118*l
        sig=sha256(raw_band(i)).hexdigest() if i<len(cached) else verify(i,l,h,f)
        data.append(f'{l},{h},{sig}\n')
        if i<len(cached):
            assert cached[i]==data[-1]
        elif mode=='stage':
            with scratch.open('ab') as out:
                out.write(data[-1].encode('ascii'))
        l=h+1
        i+=1
        if (i%20==0 and i>len(cached)) or l>M:
            print('Verified',i,'through',h,'wall',round(monotonic()-start,2),flush=True)
    assert i==COUNT
    out=HERE/NAME
    if mode in ('write','stage') and not out.exists():
        with out.open('xb') as file:
            file.write(''.join(data).encode('ascii'))
    assert out.read_text(encoding='ascii')==''.join(data)
    print('Done',i*K,'orders',round(monotonic()-start,2),flush=True)


def ledger():
    for name,lo,hi,n in [(f'ap-small-{TAG}.csv',1200000000,10**13,193),
                         (NAME,10**13,M,COUNT)]:
        src=HERE/name
        with src.open(encoding='ascii') as f:
            rows=list(DictReader(f))
        assert len(rows)==n
        for row in rows:
            l,h=int(row['low']),int(row['high'])
            assert l==lo<=h and 1000*h<1118*l
            assert len(bytes.fromhex(row['sha256']))==32
            if 'primes' in row:
                assert int(row['primes'])>=K
            lo=h+1
        assert lo==hi+1
        print('Structure',name,n,sha256(src.read_bytes()).hexdigest())


if __name__=='__main__':
    if HIGHER:
        argv.remove('--higher')
    assert __debug__ and argv[1] in ('write','check','constants','ledger','stage')
    constants(argv[2] if argv[1]=='constants' and len(argv)>2 else None)
    if argv[1] in ('write','check'):
        run(argv[1],datetime.fromisoformat(argv[2]))
    if argv[1]=='stage':
        run('stage',datetime.fromisoformat(argv[2]),int(argv[3]))
    if argv[1]!='constants' and (argv[1]!='stage' or int(argv[3])==COUNT):
        ledger()
