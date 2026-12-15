"""Check the two shorter recurrences on the computed post-stretch block."""
from pathlib import Path
from math import gcd,prod
from batch_order import pair
J=249580077006
x=y=1
for n in range(3,3775):
    d=gcd(x,y)
    if n==3774: assert d==1
    x,y=y,d+(x+y)//d
G=[1]*15000
rows=Path('after.txt').read_text(encoding='utf16').splitlines()
assert rows[-1].startswith('complete 249580077006 15000 ')
for line in rows:
    if line.startswith('24958'):
        j,g=map(int,line.split()[:2])
        G[j-J]=g
L=10**50+151
M=L*prod(G)
X,Y=pair(J-3773,M)
X-=1;Y-=1
last=0
both=single=0
for j,g in enumerate(G):
    assert X%g==Y%g==0
    M//=g
    Z=((X+Y)//g+g)%M
    gap=(X+Y+1-Z)%L
    if g!=1 or (j>0 and G[j-1]!=1):
        assert last!=gap
    else:both+=1
    if g==1:
        assert gap==0
        single+=1
    X,Y=Y%M,Z
    last=gap
print('additive matches',single,'second matches',both,'through update',J+1+len(G))
