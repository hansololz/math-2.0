"""Bound every modulus between S and N, then test the gap at N.

Run with a future UTC deadline and optionally --pilot while the independent
replay has reached 226M but the full archive is pending. Uses the local
hash-checked blocks through 50M, archived bit lengths to 226M and one
sparse term. See gap.md for the mathematical reduction.
"""
from collections import Counter
from datetime import datetime,timezone
from functools import lru_cache
from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from mmap import mmap,ACCESS_READ
from pathlib import Path
from struct import pack,unpack_from
from sys import argv
from time import monotonic,process_time
import json

from check_records import records
from memory_guard import check_memory
from confirm import CACHE,primes_to
from wide_records import B,WORK

S,N,T=226_000_000,451_853_159,21_500
Q=(N-1)//2
P=primes_to(2000)


def neighbors(c,d,Y):
    """Batched mediants. Every output is checked by its determinant."""
    h,v,k,r=0,1,1,0
    e,g=d,c
    while r+v<=Y:
        if e>=g:
            j=e//g
            if r:
                j=min(j,(Y-v)//r)
            h+=j*k
            v+=j*r
            e-=j*g
        else:
            j=(Y-r)//v
            if e:
                j=min(j,(g-1)//e)
            k+=j*h
            r+=j*v
            g-=j*e
        assert j>0
    assert v*k==h*r+1 and h*c<=v*d and r*d<k*c and r<=Y<r+v
    assert g==k*c-r*d
    return h,v,k,r,g


def control():
    for c in range(1,32):
        for d in range(1,32):
            g=c
            for y in range(40):
                g=min(g,c-(d*y)%c)
                assert neighbors(c,d,y)[-1]==g


def inputs(pilot):
    base=records('verification')+records('wide')
    ext=[json.loads(s) for s in (WORK/'extended.jsonl').read_text().splitlines()]
    rep=[json.loads(s) for s in (WORK/'independent.jsonl').read_text().splitlines()]
    assert len(base)==2000 and len(rep)>=1260
    rows=base+(ext[1500:1760] if pilot else records('wide-extra')[:260])
    assert [int(r['end']) for r in rows]==list(range(B,S+1,B))
    for i in range(2000,S//B):
        assert rows[i]['sha256']==ext[i-500]['sha256']==rep[i-1000]['sha256']
    bits=[1]+[int(r['bits']) for r in rows]
    assert bits==sorted(bits) and bits[-1]<T
    return rows,bits


def candidates(bits,guard,N=N,S=S,T=T):
    """Cover large upper estimates via interval bounds on ordered supports."""
    def upper(n):
        return bits[(n+B-1)//B]

    def lower(n):
        return bits[n//B]-1

    # Six factors >=41 are impossible. Five are too small in total.
    assert 41**6>N and 5*upper(N//41)<T
    out=set()
    for a in range(S,N-1,10_000_000):
        guard()
        z=min(a+10_000_000,N-1)
        for i,f in enumerate(P):
            if f>=41:
                break
            w=[upper(z//q)-lower(a//(f*q)) for q in P]
            # After P, treat every further prime as 2001 with no deduction.
            u=w+[upper(z//2001)]
            for j in reversed(range(len(P))):
                u[j]=max(u[j],u[j+1])

            def collect(rad):
                out.update(range((a//rad+1)*rad,z+1,rad))

            def visit(j,rad,s):
                if s>=T:
                    collect(rad)
                    return
                while j<=len(P):
                    # Best possible completion starting at this or a later
                    # prime. Bound each rank by the corresponding suffix max.
                    b,t,m=rad,s,j
                    while True:
                        b*=P[m] if m<len(P) else 2001
                        if b>z:
                            break
                        t+=u[min(m,len(P))]
                        m+=1
                    if t<T:
                        return
                    if j==len(P):
                        collect(rad)
                        return
                    visit(j+1,rad*P[j],s+w[j])
                    j+=1

            visit(i+1,f,upper(z//f))
    return sorted(out)


def bound(rows,bits,guard):
    @lru_cache(None)
    def block(i):
        assert 0<=i<500
        with (CACHE/f'{i:05d}.bin').open('rb') as src:
            buf=mmap(src.fileno(),0,access=ACCESS_READ)
        assert sha256(buf).hexdigest()==rows[i]['sha256']
        return buf

    @lru_cache(75000)
    def term(n):
        i,j=divmod(n-1,B)
        buf=block(i)
        l,r=unpack_from('<II',buf,j*4)
        assert 4*(B+1)<=l<r<=len(buf)
        return int.from_bytes(buf[l:r],'little')

    def support(n):
        fs=[]
        for q in P:
            if q*q>n:
                break
            if n%q==0:
                fs.append(q)
                while n%q==0:
                    n//=q
        if n>1:
            assert n<2001**2
            fs.append(n)
        return fs

    out=candidates(bits,guard)
    print('Interval candidates',len(out),flush=True)
    exact=Counter()
    refined=sha256()
    missed=[]
    for i,n in enumerate(out,1):
        if i%4096==0:
            guard()
        if i%100000==0:
            print('Checked',i,'refined',sum(exact.values()),'unresolved',len(missed),flush=True)
        fs=support(n)
        s=sum(bits[(n//q+B-1)//B] for q in fs)
        for q in fs[1:]:
            s-=bits[n//(q*fs[0]*B)]-1
        if s<T:
            continue
        exact[len(fs)]+=1
        refined.update(pack('<I',n))
        # At rank >=3, all intersections have index <=N/10.
        for j in range(2,len(fs)):
            q=fs[j]
            w=lcm(*(term(n//(q*u)) for u in fs[:j]))
            s-=w.bit_length()-bits[n//(q*fs[0]*B)]
            if s<T:
                break
        if s>=T:
            missed.append((s,n,fs))
    print('Refined',sorted(exact.items()),'unresolved',len(missed),sorted(missed)[-5:])
    print('SHA256 of refined indices',refined.hexdigest())
    assert not missed
    return term


def certificate(get,rows,pilot):
    a1=(43,47,47,67,71)
    assert prod(a1)==N and N==2*Q+1
    assert all(all(j%d for d in range(2,isqrt(j)+1)) for j in set(a1)|{Q})
    c=lcm(*(get(N//p) for p in set(a1)))
    h=json.loads((WORK/f'sparse-{(Q-1)//B}.json').read_text())[str(Q)]
    if not pilot:
        shifted=[json.loads(s) for s in (WORK/'shifted.jsonl').read_text().splitlines()]
        assert shifted[(Q-1)//B]['sha256']==rows[(Q-1)//B]['sha256']
        assert shifted[(Q-1)//B]['special'][str(Q)]==h
    d=lcm(get(2),int(h,16))
    U=2**(T+28)
    assert (N-S)*2**T<U
    h,v,k,r,g=neighbors(c,d,U//d)
    print('Index',N,'modulus bits',c.bit_length(),d.bit_length(),'gcd',gcd(c,d))
    print('Gap at least',g,'bits',g.bit_length())
    return c,d,U,h,v,k,r,g


def main():
    if not __debug__:
        raise ValueError('Assertions required')
    start,cpu=monotonic(),process_time()
    deadline=datetime.fromisoformat(argv[1])
    pilot='--pilot' in argv[2:]

    def guard():
        check_memory()
        if datetime.now(timezone.utc)>=deadline or (WORK/'pause').exists():
            raise TimeoutError

    guard()
    control()
    rows,bits=inputs(pilot)
    get=bound(rows,bits,guard)
    result=certificate(get,rows,pilot)
    target=Path(__file__).with_name('gap.json')
    if '--write' in argv[2:] or target.exists():
        row={name:hex(x) for name,x in zip(('C','D','U','h','v','k','l','gap'),result)}
        if not target.exists() and '--write' in argv[2:]:
            with target.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(row,indent=2)+'\n')
        assert json.loads(target.read_text())==row
    print('Seconds',round(monotonic()-start,2),'CPU',round(process_time()-cpu,2))


if __name__=='__main__':
    main()
