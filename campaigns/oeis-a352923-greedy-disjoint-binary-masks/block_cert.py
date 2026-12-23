"""Independent integer check of the (4,8) comparison inequality.
Counts, not proportions. Only the small square of blocks 0..8 is needed.
"""
from collections import Counter
from math import comb
from audit import lines

# Weights for S[a,b].  When a|b is a low Mersenne mask, S[a,b]=0.
c={(4,8):4096,(0,4):-336,(0,2):-404,(1,4):-768,(2,4):-1280,
   (0,8):-256,(0,5):-160,(0,6):-64,(1,8):-512,(2,8):-1024,
   (3,8):-2048,(0,0):-101,(0,1):-586,(0,3):1880,(1,2):1408,
   (3,4):-1024,(0,7):128,(1,6):256,(2,5):512}
assert sum(c.values())==-283
A=Counter({(4,8):-4096,(8,4):-4096})
for (a,b),v in c.items():
    assert not a&b and (v<=0 or (a,b)==(4,8) or not (a|b)&((a|b)+1))
    for j in range(b+1):
        if not a&j:A[a,j]+=v
    for j in range(a+1):
        if not b&j:A[b,j]+=v
assert all(A[a,b]==-A[b,a] for a in range(9) for b in range(9))
D=Counter()
for a in range(1,9):
    for b in range(a):
        D[a,b]+=A[a,b]
        D[a-1,b]-=A[a,b]
cost=0
check=Counter()
for k in range(9):
    m=max(D[k,b] for b in range(k+1))
    for b in range(k+1):
        D[k,b]-=m
        for i in range(k+1):
            if not i&b:
                cost-=D[k,b]
                check[i,b]+=D[k,b]
                check[b,i]-=D[k,b]
    print('D',k,*[D[k,b] for b in range(k+1)])
assert check==A
print('constant',cost)
F={}
for l in lines('blocks23.txt'):
    if l.startswith('row '):
        n,a,*row=map(int,l.split()[1:])
        F[a]=row
        if a!=8:continue
        N=1<<n
        s=lambda a,b:sum(F[a][:b+1])+sum(F[b][:a+1])-N
        residual=sum(v*s(a,b) for (a,b),v in c.items())-283*N-4096*(F[4][8]+F[8][4])
        assert sum(v*F[a][b] for (a,b),v in A.items())==residual
        assert -comb(n,n//2)*cost<=residual
        print('width',n,'overlap',s(4,8),'excess',4096*s(4,8)-283*N,'error',residual)
