from sympy import factorint
from functools import cache
@cache
def orbit(p):
    u,v=1,1
    out=set()
    while (u,v) not in out:
        out.add((u,v))
        u,v=v,(u+v)%p
    return out
def good(a,b):
    q=a*a+a*b-b*b
    for p in sorted(set(factorint(abs(q-1)))|set(factorint(abs(q+1)))):
        if (a%p,b%p) in orbit(p):return False
    return True
if __name__=='__main__':
    for a in range(6,300,6):
        for b in range(6,300,6):
            if good(a,b):print(a,b);raise SystemExit
