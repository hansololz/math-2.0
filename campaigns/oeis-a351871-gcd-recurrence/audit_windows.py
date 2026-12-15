"""File audit of the exact peak calculation with sampled direct replays."""
from pathlib import Path
from math import gcd
from collections import Counter
from hashlib import sha256
def check():
    for line in Path('windows.sha256').read_text(encoding='utf16').splitlines():
        h,name=line.split()
        with open(name,'rb') as f:
            m=sha256()
            for s in iter(lambda:f.read(1<<20),b''):m.update(s)
            assert h.lower()==m.hexdigest()
    counts=Counter()
    samples=0
    for line in open('windows2.txt'):
        m,u,r,D,n=map(int,line.split())
        assert 1<=u<m<=11 and gcd(u,m)==1 and u*m%2 and r%2 and D%2==0
        counts[m]+=n
        for j in sorted(set([0,n-1]+[i*n//17 for i in range(17)])):
            t=r+D*j
            a=u*t;b=m*t
            M=b
            assert M>1000000
            for _ in range(20000):
                g=gcd(a,b)
                a,b=b,g+(a+b)//g
                if b>M:break
            else:raise ArithmeticError((m,u,t))
            samples+=1
    print('finite windows',counts,'direct samples',samples,flush=True)
    total=0
    for i,row in enumerate(open('todo.txt')):
        A,x,B,y,M,c,n=map(int,row.split())
        assert n>0 and min(A,B,M,x,y,c)>0
        assert c+M*(n-1)<=10**18
        total+=n
        if i%3000==0:
            for j in (0,n//2,n-1):
                a,b=x+j*A,y+j*B;h=c+j*M
                for _ in range(20000):
                    if max(a,b)>h:break
                    g=gcd(a,b)
                    a,b=b,g+(a+b)//g
                else:raise ArithmeticError(i)
    print('residual rows,values',i+1,total)
    assert (i+1,total)==(3346748,4702883092)
if __name__=='__main__':check()
