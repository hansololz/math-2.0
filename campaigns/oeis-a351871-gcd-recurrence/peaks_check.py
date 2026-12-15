"""Independent peak replay and total enumeration count."""
from math import gcd
def check(lo,H):
    p=e=jmax=0
    for M in range(lo+1+(lo%2),H+1,2):
        for y0 in range(1,M,2):
            x,y=y0,M
            g=gcd(x,y)
            if g==1:continue
            x,y=y,g+(x+y)//g
            if y>M or gcd(x,y)==1:continue
            p+=1
            j=0
            while y<=M:
                g=gcd(x,y)
                x,y=y,g+(x+y)//g
                j+=1
                assert j<=20000
            jmax=max(jmax,j)
            e+=j
    print('direct',lo,H,p,e,jmax)
def total(H):
    return sum(((H//g-1)//2)*((H//g-1)//2+1)//2 for g in range(3,H//3+1,2))
def verify():
    from pathlib import Path
    data=Path('peaks.txt').read_bytes()
    lines=data.decode('utf16' if data.startswith(b'\xff\xfe') else 'utf8').splitlines()
    end=0
    sums=[0]*3
    for row in lines:
        if not row.strip():continue
        assert row.startswith('checked ')
        lo,H,R,P,E,J,a,b=map(int,row.split()[1:9])
        assert lo==end and total(H)-total(lo)==R
        assert 1<=a<b<=H and b>lo and a*b%2
        g=gcd(a,b)
        assert g>=3
        x,y=b,g+(a+b)//g
        assert gcd(x,y)>1
        for j in range(J):
            assert y<=b
            g=gcd(x,y)
            x,y=y,g+(x+y)//g
        assert y>b
        end=H
        sums=[s+t for s,t in zip(sums,[R,P,E])]
    print('replayed witnesses',end,sums)
if __name__=='__main__':
    check(0,5000);check(5000,7500)
    print(total(5000),total(7500)-total(5000))
