from math import gcd
from collections import Counter
C=Counter()
def run(m,u,r,D,n):
    def rec(A,a,B,b,M,c,N,k):
        if b>c and b+(N-1)*B>c+(N-1)*M:
            C[m,'passed']+=N;return
        h=gcd(A,B)
        L=abs(A*b-B*a)//h
        if not L:
            assert a%(A//h)==0
            rec(B,b,h,a//(A//h)+(A+B)//h,M,c,N,k+1)
            return
        period=L//gcd(h,L)
        if period>300 or N<20000 or k>30:
            C[m,'pending']+=N
            print(A,a,B,b,M,c,N,file=f)
            return
        for j in range(period):
            x=a+j*A;y=b+j*B
            g=gcd(x,y)
            assert A*period%g==B*period%g==0
            rec(B*period,y,(A+B)*period//g,g+(x+y)//g,M*period,c+j*M,(N-1-j)//period+1,k+1)
    C[m,'start']+=n
    rec(m*D,m*r,D,r+u+m,m*D,m*r,n,0)
with open('todo.txt','w') as f:
    for row in open('windows2.txt'):run(*map(int,row.split()))
print(C)
for m in range(3,12,2):assert C[m,'start']==C[m,'pending']+C[m,'passed']

