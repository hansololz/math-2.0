"""Produce a finite list of sufficient obstructions for odd 61-smooth indices.

Search only. The independent proof check is check_smooth.py. Input is the
scratch table of masks from masks.py and tail_flags.py through 100 million.
"""
from csv import writer
from pathlib import Path
from sys import argv

from masks import masks
from density import primes

HERE = Path(__file__).resolve().parent
N = 10**8


def find():
    if not __debug__:
        raise ValueError('need assertions')
    flags = masks(1000)
    P = primes(61)[1:]
    cap = {}
    for p in P:
        y = p
        while y*p<=N:
            y *= p
        if not flags[y]&2:
            cap[p] = y
    assert cap == {29:29**5,37:37**5,59:59**4}
    minimal = set()
    seen = set()
    def visit(n,start,support):
        if n>N:
            return
        if flags[n]&2:
            if all(not flags[n//p]&2 for p in set(support)):
                minimal.add(n)
            return
        for i in range(start,len(P)):
            p = P[i]
            if n*p>N:
                break
            visit(n*p,i,support+(p,))
    visit(1,0,())
    proof = {(d,2,3) for d in minimal}
    extras = []
    def explore(n,start,divs):
        if n<=N and flags[n]&2:
            return
        if n>N and any(n%d==0 for d in minimal):
            return
        seen.add(n)
        expanded = [p for p in cap if n%cap[p]==0]
        if expanded or n>N:
            if n==59**4:
                pass
            elif n==5*59**4:
                proof.update([(5*59**3,3,2),(5*59**3,4,2)])
            else:
                d,b = next((d,b) for b in range(3,10000) if (n-1)%b==0
                           and all((p-1)%b==0 for p in expanded)
                           for d in sorted(divs) if flags[d]&flags[b]&1)
                extras.append((n,d,b))
                proof.add((d,b,2))
        for i in range(start,len(P)):
            p = P[i]
            if p in expanded:
                continue
            if n*p<=N and flags[n*p]&2:
                continue
            new = {v*p for v in divs if v*p<=N}
            if not any(flags[v]&2 for v in new):
                explore(n*p,i,divs|new)
    explore(1,0,{1})
    print('minimal 3-obstructions',len(minimal),'survivors',len(seen),'extra cases',extras)
    print('largest obstruction',max(minimal))
    return sorted(proof)


if __name__=='__main__':
    rows = find()
    target = HERE/'smooth.csv'
    if argv[1:]==['--export']:
        with target.open('x',encoding='ascii',newline='') as f:
            out = writer(f,lineterminator='\n')
            out.writerow(('divisor','predecessor_divisor','common_prime'))
            out.writerows(rows)
    else:
        from csv import reader
        with target.open() as f:
            assert rows==[tuple(map(int,row)) for row in list(reader(f))[1:]]
