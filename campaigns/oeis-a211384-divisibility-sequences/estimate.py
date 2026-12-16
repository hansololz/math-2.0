"""Direction-finding simulation of the finite mask obstruction. Not a bound."""
from bisect import bisect_right
from array import array
from math import log1p
from random import Random
from sys import argv
from datetime import datetime,timezone

from density import primes
from masks import masks


def trial(count,seed,blocks,deadline):
    N=blocks*100000
    flags=masks(blocks)
    ps=primes(N)
    weight=array('d',[0,0])
    for p in ps[1:]:
        weight.append(weight[-1]-log1p(-2/p))
    rng=Random(seed)
    def multiply(divs,p):
        w=0
        base=len(divs)
        h=p
        while h<=N:
            for i in range(base):
                d=divs[i]*h
                if d<=N:
                    w|=flags[d]
                    divs.append(d)
            if rng.randrange(p):
                break
            h*=p
        return w
    survived=0
    for i in range(count):
        if not i%4096 and datetime.now(timezone.utc)>=deadline:
            raise TimeoutError
        pair=([1],[1])
        bits=[multiply(pair[0],2),0]
        j=1
        while True:
            # Skip a run of primes dividing neither side. Contributions
            # add on the negative log scale. This is a floating pilot.
            x=weight[j]+rng.expovariate(1.0)
            j=bisect_right(weight,x,j+1)-1
            if j>=len(ps):
                survived+=1
                break
            v=rng.getrandbits(1)
            bits[v]|=multiply(pair[v],ps[j])
            if bits[0]&bits[1]:
                break
            j+=1
    print('simulation only',count,seed,N,survived,survived/count)


if __name__=='__main__':
    trial(*map(int,argv[1:4]),datetime.fromisoformat(argv[4]))
