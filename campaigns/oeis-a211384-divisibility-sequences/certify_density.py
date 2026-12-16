"""Second CRT calculation. No imports from the other density scripts.

Count discarded mass from below, over ordered consecutive residues.
Use the confirmed block hashes and independently recompute the masks.
For each side, sum over disjoint cases for the first included small prime.
For the joint tree, skip strings of neutral primes in a forward loop.
"""
from array import array
from bisect import bisect_right
from collections import Counter
from csv import DictReader
from datetime import datetime, timezone
from functools import lru_cache
from hashlib import sha256
import json
from math import gcd,isqrt
from pathlib import Path
from sys import argv
from time import monotonic,process_time

from memory_guard import check_memory

Q = 2**84
M = 2**5 * 3**3 * 5**2 * 7**2
CACHE = Path(__file__).resolve().parents[2]/'.local'/'a211384-run'/'table'
UTC = timezone.utc


def join(x,y):
    # Combine two lower bounds on rejected fractions via 1-(1-x)(1-y).
    return x+(Q-x)*y//Q


def list_primes(n):
    # Odd-only, with index i representing 2*i+1.
    f = bytearray([1])*((n+1)//2)
    f[0] = 0
    for j in range(1,(isqrt(n)+1)//2):
        if f[j]:
            p = 2*j+1
            a = p*p//2
            f[a::p] = bytes(len(range(a,len(f),p)))
    return [2]+[2*i+1 for i in range(1,len(f)) if f[i]]


def base_classes():
    # Actual enumeration, independent of the prime-power weight formula.
    classes = Counter()
    for r in range(0,M,2):
        classes[gcd(r,M),gcd(r-1,M)] += 1
        classes[gcd(r,M),gcd(r+1,M)] += 1
    assert sum(classes.values()) == M and len(classes)==875
    return classes


class Paused(Exception):
    pass


def guard():
    check_memory()
    if datetime.now(UTC) >= until or (CACHE/'hold-cert').exists():
        raise Paused()


def check_flags(blocks):
    rows = [json.loads(line) for line in (CACHE/'checked.jsonl').read_text().splitlines()]
    assert len(rows) >= min(blocks,1000)
    result = array('H',[0])
    factors = [2,3,5,7,11,13,17,19,23]
    if blocks>500:
        ledger = [json.loads(line) for line in (CACHE/'tail-checks.jsonl').read_text().splitlines()]
        assert len(ledger)>=min(blocks,1000)-500
    if blocks>1000:
        folder=CACHE.parents[1]/'a211384-dec16'
        extra=[json.loads(line) for line in (folder/'independent.jsonl').read_text().splitlines()[:1000]]
        with Path(__file__).with_name('wide.csv').open(encoding='ascii') as src:
            archive=list(DictReader(src))
        assert len(extra)==len(archive)==1000
    for i in range(blocks):
        guard()
        if i>=1000:
            raw=(folder/f'{i:05d}.flags').read_bytes()
            a,b=extra[i-1000],archive[i-1000]
            assert (i+1)*100000==a['end']==int(b['end']) and len(raw)==200000
            assert a['sha256']==b['sha256']
            assert a['flags_sha256']==b['flags_sha256']==sha256(raw).hexdigest()
            result.frombytes(raw)
            continue
        if i>=500:
            # tail_flags.py verifies both byte-wise extraction methods before
            # it discards each reconstituted SHA-256 checked block.
            raw = (CACHE/f'{i:05}.flags').read_bytes()
            assert len(raw)==200000
            assert ledger[i-500]==[(i+1)*100000,sha256(raw).hexdigest()]
            result.frombytes(raw)
            continue
        data = (CACHE/f'{i:05}.bin').read_bytes()
        assert sha256(data).hexdigest()==rows[i]['sha256']
        offsets = array('I')
        offsets.frombytes(data[:400004])
        flags = array('H')
        for j in range(100000):
            x = int.from_bytes(data[offsets[j]:offsets[j+1]],byteorder='little')
            rem = x % 223092870
            bits = 0
            for p in reversed(factors):
                bits = 2*bits + (rem%p==0)
            flags.append(bits)
        assert flags.tobytes()==(CACHE/f'{i:05}.flags').read_bytes()
        result.extend(flags)
        if (i+1)%50==0:
            print('Verified flags through',100000*(i+1),flush=True)
    return result


class Lower:
    def __init__(self,blocks,H,Y,cap,valuations,overlap=False):
        self.valuations = valuations
        self.bound = blocks*100000
        assert M<=self.bound and max(H,cap)*Y<=self.bound
        check_memory(2 * (self.bound + 1))
        self.flags = check_flags(blocks)
        self.H,self.Y,self.cap = H,Y,cap
        P = list_primes(self.bound)
        assert P[:5]==[2,3,5,7,11] and P[9999]==104729
        self.ps = P[4:]
        self.cut = bisect_right(self.ps,Y)
        self.overlap = overlap
        if overlap:
            # Lower bound the probability of no simultaneous selections.
            tail = 100000
            assert self.bound>=tail
            self.legal=[0]*(self.cut+1)
            z=Q*(tail-1)//tail
            for j in range(bisect_right(self.ps,tail)-1,-1,-1):
                q=self.ps[j]
                z=z*q*(q-2)//((q-1)**2)
                if j<=self.cut:
                    self.legal[j]=z
            assert min(self.legal)>0
        self.memo = {}
        self.bases = P[:self.cut+4]
        self.nodes = 0
        self.t = monotonic()

    @lru_cache(maxsize=250000)
    def reduce(self,d):
        # Keep the longest initial product of the sorted prime factors that fits.
        while d>self.cap:
            d //= next(p for p in reversed(self.bases) if not d%p)
        return d

    @lru_cache(maxsize=10000)
    def overflow_groups(self,d):
        # Newly available range when the current top divisor d is too big.
        if d==1:
            return {}
        v = d//next(p for p in reversed(self.bases) if d%p==0)
        bymask = self.overflow_groups(v).copy()
        for i in range(bisect_right(self.ps,self.bound//d),bisect_right(self.ps,self.bound//v)):
            p = self.ps[i]
            b = self.flags[p*v]
            if b:
                z = bymask.get(b,0)
                bymask[b] = z+(Q-z)//p
        return bymask

    def rejects(self,d,mask,start,save=False):
        # Direct sum for the first included prime. Terms below the square
        # root may bring further factors. Larger primes act individually.
        stop = self.bound//d
        P = self.ps
        top = bisect_right(P,stop)
        split = bisect_right(P,isqrt(stop))
        rows = [0]*(self.cut+1) if save else None
        tail = 0
        idx = top-1
        first = []
        for i in range(start,split):
            p = P[i]
            while idx>=split and p*P[idx]>stop:
                q = P[idx]
                if self.flags[q*d]&mask:
                    tail += (Q-tail)//q
                if save and idx<=self.cut:
                    rows[idx] = tail
                idx -= 1
            if self.flags[p*d]&mask:
                first.append(Q)
            else:
                first.append(join(tail,self.rejects(p*d,mask,i+1)))
        while idx>=max(start,split):
            q = P[idx]
            if self.flags[q*d]&mask:
                tail += (Q-tail)//q
            if save and idx<=self.cut:
                rows[idx] = tail
            idx -= 1
        if save:
            # Compute suffixes including the rejection when the current
            # prime is present, or move on if it is absent.
            for i in range(split-1,-1,-1):
                p = P[i]
                tail = first[i]//p + (p-1)*tail//p
                if i<=self.cut:
                    rows[i] = tail
            return rows
        rejected, unassigned = 0,Q
        for j,z in enumerate(first,start):
            p = P[j]
            rejected += (unassigned//p)*z//Q
            unassigned = (p-1)*unassigned//p
        return rejected+unassigned*tail//Q

    def one(self,d,m,start):
        if not m:
            return 0
        d = self.reduce(d)
        if (d,m) not in self.memo:
            guard()
            z = 0
            for f,w in self.overflow_groups(d).items():
                if f&m:
                    z = join(z,w)
            vector = self.rejects(d,m,0,True)
            self.memo[d,m] = [join(z,v) for v in vector]
        return self.memo[d,m][start]

    def tree(self,e,o,start=0):
        self.nodes += 1
        if not self.nodes%100000:
            guard()
        a,b = self.flags[e],self.flags[o]
        if a&b:
            return Q
        rejected = 0
        mass = Q
        if e*o<=self.H:
            for j in range(start,self.cut):
                p = self.ps[j]
                part = mass//p
                power = p
                while True:
                    z = self.tree(e*power,o,j+1)+self.tree(e,o*power,j+1)
                    if not self.valuations or self.bound//(e*o*power)<p:
                        rejected += part*z//Q
                        break
                    rejected += (part*(p-1)//p)*z//Q
                    part //= p
                    power *= p
                mass = mass*(p-2)//p
            start = self.cut
        x,y = self.one(e,b,start),self.one(o,a,start)
        last = join(x,y)
        if self.overlap and a+b<511:
            bit = 1
            while bit&(a+b):
                bit *= 2
            u,v = max(x,self.one(e,b+bit,start)),max(y,self.one(o,a+bit,start))
            # Independent rejection includes both sides passing their
            # original tests but failing the extra-prime test.
            extra = last+(u-x)*(v-y)//Q
            z = self.legal[start]
            last = max(last,(extra+z-Q)*Q//z)
        return rejected + mass*last//Q


def main(blocks,H,Y,cap,label):
    assert label.isalnum() and __debug__ and 11<=Y<=2000 and 0<cap
    start,cpu = monotonic(),process_time()
    name = f'hybrid-{blocks}-{H}-{Y}-{cap}-{label}'
    reference = {}
    for line in (CACHE.parent/(name+'.jsonl')).read_text().splitlines():
        e,o,c,x = json.loads(line)
        assert (e,o) not in reference and 0<=x<=10**24
        reference[e,o] = (c,x)
    classes = base_classes()
    assert classes==Counter({k:v[0] for k,v in reference.items()})
    engine = Lower(blocks,H,Y,cap,label in ('valuations','overlap'),label=='overlap')
    result = CACHE.parent/(name+'-lower.jsonl')
    total = 0
    maxdiff = 0
    last = monotonic()
    with result.open('w',encoding='ascii') as out:
        for j,((e,o),w) in enumerate(classes.most_common(),1):
            guard()
            z = engine.tree(e,o)
            assert 0<=z<=Q
            near = 10**24 - 10**24*z//Q
            diff = abs(near-reference[e,o][1])
            maxdiff = max(maxdiff,diff)
            # Only a diagnostic. The lower bound on exclusions stands alone.
            assert diff<=10**14,(e,o,near,reference[e,o][1])
            out.write(json.dumps([e,o,w,z])+'\n')
            out.flush()
            total += w*z
            if monotonic()-last>30:
                print(j,'of',len(classes),'memo',len(engine.memo),'seconds',
                      round(monotonic()-start,2),flush=True)
                last = monotonic()
    print(name,'upper / 10^24',10**24-10**24*total//(M*Q),'maximum discrepancy',maxdiff,
          'nodes',engine.nodes,'wall',round(monotonic()-start,2),
          'cpu',round(process_time()-cpu,2),flush=True)


if __name__=='__main__':
    until = datetime.fromisoformat(argv[5])
    main(*map(int,argv[1:5]),argv[6])
