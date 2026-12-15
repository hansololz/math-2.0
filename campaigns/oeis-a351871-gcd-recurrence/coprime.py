from math import gcd
from collections import Counter
def first(a,b):
    for i in range(100):
        g=gcd(a,b)
        if g==1:return i
        a,b=b,g+(a+b)//g
    raise AssertionError((a,b))
if __name__=='__main__':
    L=[(first(a,b),a,b) for a in range(1,257) for b in range(1,257)]
    print(max(L),Counter(i for i,a,b in L))
    top=max(L)[0];
    for i,a,b in L:
        if i==top:print(i,a,b)

