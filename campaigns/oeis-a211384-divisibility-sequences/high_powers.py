"""Find forbidden products for odd smooth indices using 3 | A(d).

Prepare the masks through 200M and the reviewed prime-power residues.
The pilot uses the live paired prefix in place of the last archive.
Every retained witness and the resulting bound are checked separately.
"""
from collections import Counter
from itertools import combinations
from math import isqrt
from sys import argv

from masks import masks
from stream_records import records,lines,HERE,WORK,B
from sparse_three import read,HIGH

OUT=HERE/'high-powers.txt'


def sparse(front):
    # Only use the part which runs from block 6076 onward also regenerate.
    old=records('wide-extra')+records('stream')+front
    top=2000+len(old)
    extra=set()
    for i,(digest,vs) in read().items():
        if not (6076<=i<top or any(6076//p<=i<top//p for p in (2,3,5))):
            continue
        r=old[i-2000]
        assert int(r['end'])==B*(i+1) and r['sha256']==digest
        extra.update(n for n,x in vs if x==0)
    return extra


def search(pilot):
    F=masks(2000)
    N=len(F)-1
    primes=[p for p in range(3,1000,2) if all(p%i for i in range(2,isqrt(p)+1))]
    extra=records('wide-gcd-extra')+records('stream-gcd')
    if pilot:
        front=[]
        for a,b in lines(WORK/'twin.jsonl'):
            assert a['families']==b['families'] and a['sha256']==b['sha256']
            front.append(a)
            for p,j,g in b['families']:
                extra.append(dict(p=p,n=p**j,gcd=g))
    else:
        front=records('twin')
        extra+=records('twin-gcd')
    selected=sparse(front)

    def forbidden(n):
        return F[n]&2 if n<=N else n in selected

    high={int(r['p']):int(r['n']) for r in extra if int(r['gcd'])%3==0}
    proof=set()
    free={}
    for p in primes:
        ds=[]
        u=p
        while u<=N and not F[u]&2:
            ds.append(u)
            u*=p
        if u<=N:
            proof.add(u)
        elif p in high:
            proof.add(high[p])
        else:
            free[p]=ds
    # An edge joins two bases when no product found so far forbids them.
    adj={p:set() for p in free}
    for p,q in combinations(free,2):
        z=min((x*y for x in free[p] for y in free[q]
               if x*y<=HIGH and forbidden(x*y)),default=None)
        if z is None:
            adj[p].add(q)
        else:
            proof.add(z)
    best={}
    counts=Counter()

    def visit(candidates,chosen,ds):
        if chosen:
            j=len(chosen)
            counts[j]+=1
            if j not in best or chosen[-1]<best[j][-1]:
                best[j]=chosen
        for p in sorted(candidates):
            add=[x*y for x in ds for y in free[p] if x*y<=HIGH]
            z=min((d for d in add if forbidden(d)),default=None)
            if z is None:
                visit(candidates&adj[p],chosen+[p],ds+add)
            else:
                proof.add(z)

    visit(set(free),[],[1])
    print('Free',len(free),'witnesses',len(proof),'counts',sorted(counts.items()))
    print('First supports',best)
    return ''.join(str(d)+'\n' for d in sorted(proof))


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--write']):
        raise ValueError('Use assertions and optionally --pilot or --write')
    data=search(argv[1:]==['--pilot'])
    if argv[1:]==['--write'] and not OUT.exists():
        with OUT.open('x',encoding='ascii',newline='') as f:
            f.write(data)
    if argv[1:]!=['--pilot']:
        assert OUT.read_text()==data
