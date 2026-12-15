from sympy import factorint
from math import isqrt
def walk(points,limit):
    S=set(points)
    count=0
    while len(S)>1:
        n=min(S)
        if n>limit:break
        p=max(factorint(n))
        S.remove(n)
        S.add(n+n//p+1)
        count+=1
    print(len(S),sorted(S)[:10],count,flush=True)
    return S
if __name__=='__main__':
    walk(map(int,open('boundary.txt')),10**11)
