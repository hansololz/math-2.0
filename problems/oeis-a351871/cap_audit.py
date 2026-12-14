"""Independent reverse-edge certificate checks for cap.md.
Check the saved cycle cover by contracting cycles and testing acyclicity.
For the weighted graph use exact powers with integer numerators, no rounding.
All graph edges here are generated backward. Run with assertions enabled.
"""
from pathlib import Path
from collections import Counter,deque
from math import gcd
from time import perf_counter
from array import array

short=(2,3,1)
long=short+(2,1,1)*5

def undo(m,word,x,y):
    if gcd(x,y,m)!=1:return -1
    for g in reversed(word):
        x,y=(g*(y-g)-x)%m,x
        if gcd(x,y,m)!=1:return -1
    return x*m+y

def arcs(m,w):
    nxt=array('i',[-1])*(m*m)
    for j in range(m*m):
        i=undo(m,w,*divmod(j,m))
        if i!=-1:
            assert nxt[i]==-1
            nxt[i]=j
    return nxt

def check_forbidden(w,p,laps):
    word=sum(((short,long)[int(c)] for c in w),())
    for i in range(p*p):
        current=i
        for _ in range(laps):
            current=undo(p,word,*divmod(current,p))
            if current<0:break
        assert current==-1,(i,p,laps)

def certificate():
    m=715
    order=m*m
    a,b=arcs(m,short),arcs(m,long)
    counts=Counter(int(i>=0)+int(j>=0) for i,j in zip(a,b))
    assert counts=={0:105820,1:279405,2:126000}
    print('edge degrees',counts,flush=True)
    data=Path("cap_direct.txt").read_text(encoding='utf16').splitlines()
    eliminated={}
    for s in Path("cap_exit.txt").read_text(encoding='utf16').splitlines():
        if s.startswith('covered'):continue
        v,n,p,k=map(int,s.split())
        assert p in (17,19) and k>0
        eliminated[v]=(n,p,k)
    reps=array('i',range(order))
    taken={}
    cycles=[]
    cost=0
    for s in data:
        if not s.startswith('cycle '):continue
        _,start,w=s.split()
        start=int(start)
        assert w and set(w)<={'0','1'}
        j=start
        for bit in w:
            assert j>=0 and j not in taken
            reps[j]=start
            taken[j]=int(bit)
            if start not in eliminated:
                assert bit=='1' and (j//m%5,j%m%5)==(4,0)
            else:assert (j//m%5,j%m%5)!=(4,0)
            j=(a,b)[int(bit)][j]
        assert j==start
        cycles.append(len(w))
        if start in eliminated:
            n,p,k=eliminated.pop(start)
            assert n==len(w)
            check_forbidden(w,p,k)
            cost+=n*(2+k)
    assert sorted(cycles)==[11,13,30,31,55,65,65,204] and not eliminated and cost==1727
    print('closed walks',cycles,len(taken),'cost',cost,flush=True)
    # Identify every vertex with its cycle representative. Remove only the
    # certified internal edges, not arbitrary edges between cycle vertices.
    indeg=array('i',[0])*order
    other={}
    for i in range(order):
        if i in taken:
            j=(a,b)[1-taken[i]][i]
            if j>=0:
                other.setdefault(reps[i],[]).append(reps[j])
                indeg[reps[j]]+=1
        else:
            for j in (a[i],b[i]):
                if j>=0:indeg[reps[j]]+=1
    todo=deque(i for i in range(order) if reps[i]==i and not indeg[i])
    visited=0
    longest=array('i',[0])*order
    while todo:
        i=todo.popleft()
        visited+=1
        edges=other.get(i,()) if i in taken else tuple(reps[j] for j in (a[i],b[i]) if j>=0)
        for j in edges:
            assert indeg[j]>0
            indeg[j]-=1
            longest[j]=max(longest[j],longest[i]+1)
            if indeg[j]==0:todo.append(j)
    assert visited==order-len(taken)+len(cycles)
    assert max(longest)+cost+3<3000
    print('acyclic contracted',visited,'maximum remaining edges',max(longest),flush=True)
    # Check the exceptional residue's forced exits with reverse images.
    assert arcs(5,long)[20]==20 and arcs(5,short)[20]==6
    assert arcs(5,short)[6]==5 and arcs(5,long)[6]==-1
    assert arcs(5,short)[5]==arcs(5,long)[5]==-1

def weighted():
    # Check a strictly contracting power on the return graph of 02.
    m=715
    A,B,D=681167,587148,10**6
    assert A**14*6**3>=D**14 and B**14*12**3>=D**14
    a,b=arcs(m,(2,1,3)),arcs(m,(2,1,3,2,1,1))
    assert all(j==-1 or i!=-1 for i,j in zip(a,b))
    # Work only on nonzero rows. An edge to a zero row contributes 1 at
    # the initial all-ones vector, then 0 at every subsequent power.
    live=[i for i,x in enumerate(a) if x!=-1]
    ids={i:k for k,i in enumerate(live)}
    rows=[(ids.get(a[i],-1),ids.get(b[i],-1)) for i in live]
    v=[A+(B if b[i]!=-1 else 0) for i in live]+[0]
    print('power 1',len(live),max(v),flush=True)
    for n in range(2,322):
        v=[A*v[i]+B*v[j] for i,j in rows]+[0]
        if n%50==0 or n==321:
            mx=max(v)
            up=(10**12*mx+D**n-1)//D**n
            print('exact power',n,'ceil 1e12 norm',up,flush=True)
    assert mx<D**321 and up<=996771798371
    print('verified weighted power',flush=True)

if __name__=='__main__':
    assert __debug__
    start=perf_counter()
    certificate()
    weighted()
    print('complete',round(perf_counter()-start,3))
