"""Check the obstruction list for odd composite indices with primes below 1000.

Ordinary mode verifies the combinatorics of the list and the large-power
residues. With --table check the other witnesses against authenticated
terms or masks as in the independent density calculation. --pilot uses
a freshly generated provisional list in place of an archive.
"""
from collections import Counter,defaultdict
from hashlib import sha256
from math import gcd,isqrt
from struct import unpack_from
from sys import argv
import json

from check_records import records,HERE,B
from masks import CACHE
from wide_records import WORK,prefix


def prime(p):
    return p>=2 and all(p%j for j in range(2,isqrt(p)+1))


def evaluate(ds, families=False):
    ps=[p for p in range(3,1000,2) if prime(p)]
    thresholds={p:1 for p in ps}
    blocked=set()
    for n in ds:
        x=n
        mask=0
        for p in ps:
            if x%p:
                continue
            mask|=1<<p
            count=0
            while x%p==0:
                count+=1
                x//=p
            thresholds[p]=max(thresholds[p],count)
        assert x==1 and mask
        blocked.add(mask)
    # Add a prime from the other end. A forbidden subset need only
    # be tested when its least element is inserted.
    groups=defaultdict(list)
    for mask in blocked:
        groups[mask&-mask].append(mask)
    allowed=[0]
    for p in reversed(ps):
        b=1<<p
        if b in blocked:
            continue
        forbid=[m^b for m in groups[b]]
        added=[s|b for s in allowed if all(s&t!=t for t in forbid)]
        allowed.extend(added)
    counts=Counter(m.bit_count() for m in allowed)
    earliest={j:min(m.bit_length()-1 for m in allowed if m.bit_count()==j)
              for j in counts if j}
    print('Distinct forbidden supports',len(blocked),'largest threshold',max(thresholds.values()))
    print('Allowed by size',sorted(counts.items()))
    print('Least possible prime bound for each size',sorted(earliest.items()))
    if families:
        assert max(counts) == 4
        return thresholds, [tuple(p for p in ps if m>>p&1)
                            for m in allowed if m.bit_count()==4]
    return earliest


def large(ds,pilot):
    if not ds:
        return
    gs={int(row['n']):row for name in ('wide-gcd-extra','stream-gcd')
        for row in records(name)}
    if pilot:
        with (WORK/'twin.jsonl').open('rb') as f:
            for s in f:
                if not s.endswith(b'\n'):
                    break
                a,b=json.loads(s)
                assert a['families']==b['families'] and a['sha256']==b['sha256']
                for (p,j,g),r in zip(b['families'],b['residues'],strict=True):
                    gs[p**j]=dict(p=p,j=j,gcd=g,residue=r)
    else:
        gs.update({int(r['n']):r for r in records('twin-gcd')})
    a=prefix(1000)
    pure=[n for n in ds if n in gs]
    other=sorted(set(ds)-set(pure))
    for n in pure:
        p,j,r,g=[int(gs[n][k]) for k in ('p','j','residue','gcd')]
        assert prime(p) and p**j==n and 2<p<1000
        assert 0<=r<a[p-1] and gcd(a[p-1],r)==g and g%3==0
    print('Large prime powers',len(pure),'large mixed products',len(other))
    return other


def check_sparse(ns):
    archive=records('wide-extra')+records('stream')+records('twin')
    todo=set(ns)
    with (WORK/'sparse-three.jsonl').open('rb') as f:
        for row in f:
            i,digest,values=json.loads(row)
            for n,r in values:
                if n in todo:
                    assert r==0 and (n-1)//B==i
                    ref=archive[i-2000]
                    assert int(ref['end'])==(i+1)*B and ref['sha256']==digest
                    todo.remove(n)
    assert not todo
    print('Matched sparse residues',len(ns))


def table(ds):
    needed=defaultdict(list)
    for d in ds:
        needed[(d-1)//B].append((d-1)%B)
    history=records('verification')
    flags=records('wide')
    mid=[json.loads(row) for row in (CACHE/'tail-checks.jsonl').read_bytes().splitlines()]
    for i,offsets in sorted(needed.items()):
        if i<500:
            raw=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(raw).hexdigest()==history[i]['sha256']
            for j in offsets:
                x,y=unpack_from('<II',raw,4*j)
                assert 4*(B+1)<=x<y<=len(raw)
                assert int.from_bytes(raw[x:y],'little')%3==0
        else:
            raw=((CACHE if i<1000 else WORK)/f'{i:05d}.flags').read_bytes()
            assert len(raw)==2*B
            if i<1000:
                assert mid[i-500]==[(i+1)*B,sha256(raw).hexdigest()]
            else:
                row=flags[i-1000]
                assert int(row['end'])==(i+1)*B and sha256(raw).hexdigest()==row['flags_sha256']
            for j in offsets:
                assert unpack_from('<H',raw,2*j)[0]&2
        del raw
    print('Verified against table',len(ds),'divisors across',len(needed),'blocks')


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--table']):
        raise ValueError('Use assertions and optionally --pilot or --table')
    pilot=argv[1:]==['--pilot']
    if pilot:
        from high_powers import search
        text=search(True)
    else:
        text=(HERE/'high-powers.txt').read_text()
    ds=[int(row) for row in text.splitlines()]
    assert ds==sorted(set(ds)) and min(ds)>1
    sparse=large([d for d in ds if d>2000*B],pilot)
    evaluate(ds)
    if argv[1:]==['--table']:
        check_sparse(sparse or [])
        table([d for d in ds if d<=2000*B])
