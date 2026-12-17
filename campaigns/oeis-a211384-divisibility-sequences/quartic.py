"""Find extra divisors with 3 | A(d) for the four-exponent count."""
from sys import argv

from check_high_powers import evaluate
from high_powers import search, sparse, HIGH
from masks import masks
from stream_records import WORK, HERE, records, lines

OUT = HERE/'quartic.txt'


def extra(ds,pilot):
    thresholds, sets = evaluate(ds,True)
    front = [r for r,_ in lines(WORK/'twin.jsonl')] if pilot else records('twin')
    zero = sparse(front)
    f = masks(2000)
    proof = set(ds)

    def forbidden(n):
        return f[n]&2 if n<len(f) else n in zero

    for s in sets:
        mult = {1}
        for p in s:
            x = p
            added = set()
            while x<=HIGH:
                added.update(d*x for d in mult if d*x<=HIGH)
                x *= p
            mult.update(added)

        def visit(i,factors):
            for j in range(i,len(primes)):
                q = primes[j]
                prev = factors
                for k in range(1,thresholds[q]):
                    new = {q*x for x in prev if q*x<=HIGH}
                    if not new:
                        break
                    hit = min((d for d in new if forbidden(d)),default=0)
                    if hit:
                        proof.add(hit)
                        break
                    visit(j+1,new)
                    prev = new

        # It suffices to use products involving a single extra prime,
        # then products only among the extra primes not already blocked.
        primes = []
        for q,b in thresholds.items():
            if q in s or b==1:
                continue
            hit = min((q*d for d in mult if q*d<=HIGH and forbidden(q*d)),default=0)
            if hit:
                proof.add(hit)
            else:
                primes.append(q)
        visit(0,mult)
    return sorted(proof-set(ds))


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--write']):
        raise ValueError('Use assertions and optionally --pilot or --write')
    pilot = '--pilot' in argv
    src = search(True) if pilot else (HERE/'high-powers.txt').read_text()
    rows = extra(list(map(int,src.splitlines())),pilot)
    print('Extra divisors',len(rows))
    text = ''.join(f'{n}\n' for n in rows)
    if pilot:
        (WORK/'pilot-quartic.txt').write_text(src+'---\n'+text,encoding='ascii')
    else:
        if '--write' in argv and not OUT.exists():
            with OUT.open('x',encoding='ascii',newline='') as f:
                f.write(text)
        assert OUT.read_text()==text
