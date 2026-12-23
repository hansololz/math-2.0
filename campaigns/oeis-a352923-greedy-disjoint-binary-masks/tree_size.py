"""Compute chronological return-tree subtree sizes for a finite width."""
from check import fast,greedy
from escapes import data
import sys

def run(b):
    f=data(22)
    for n in range(1,b+1):
        N=1<<n
        M=N-1
        T=[1]*N
        deg=[0]*N
        children=[[] for _ in range(N)] if n==5 else None
        x=0;count=0
        while x!=M:
            a=x
            while True:
                y=f[x]
                count+=1
                if y<N:break
                x=y
            p=M-x%N
            deg[p]+=1
            T[p]+=T[a]
            if children is not None:children[p].append(a)
            x=y
        assert T[M]==N and sum(deg)==M
        if n<=9:
            a=greedy(M)
            assert all(f[x]==y for x,y in zip(a,a[1:])) and count==len(a)-2
        fails=[i for i in range(N) if T[i]>1<<deg[i]]
        print(n,len(fails),[(i,T[i],deg[i]) for i in fails[:2]])
        if n==5:
            assert fails==[28] and T[28]==6
            print('edges',[(j,children[j]) for j in [28,3,27,4,11,20]])
if __name__=='__main__':run(int(sys.argv[1]))
