from math import gcd
from time import perf_counter
def run(B,H):
    seen={}
    hits=set()
    t=perf_counter()
    for y in range(1,B+1,2):
        for x in range(1,B+1,2):
            a,b=x,y
            while max(a,b).bit_length()<=H:
                if (a,b) in seen:
                    assert seen[a,b]!=(x,y)
                    break
                seen[a,b]=x,y
                g=gcd(a,b)
                a,b=b,g+(a+b)//g
            else:hits.add((a,b))
    print(B,H,len(seen),len(hits),perf_counter()-t)
if __name__=='__main__':
    for B in (50,100,200):run(B,64)
