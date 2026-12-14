"""Labeled independent frontier check. Each value carries a real starting witness."""
from witness import largest,prime
from math import isqrt
from heapq import heapify,heappop,heappush
from time import perf_counter
from pathlib import Path
from functools import lru_cache
from bisect import bisect_right
def seeds(B):
    high=isqrt(B)
    prime_list=[]
    sieve=bytearray(high+1)
    for i in range(2,high+1):
        if not sieve[i]:
            prime_list.append(i)
            for j in range(i*i,high+1,i):sieve[j]=1
    S={}
    def visit(q,j):
        last=prime_list[j] if q>1 else 1
        lo=(B-1)//q
        for p in range(max(lo,last,2),B//q+1):
            if prime(p):
                n=p*q
                y=n+q+1
                assert n<=B<y
                if y not in S or n<S[y][0]:S[y]=(n,1)
        for i in range(bisect_right(prime_list,isqrt(B//q))-1,j-1,-1):
            visit(q*prime_list[i],i)
    visit(1,0)
    return S
def walk(S,cut):
    t=perf_counter()
    print('inputs',len(S),min(S),max(S),flush=True)
    Q=list(S)
    heapify(Q)
    i=0
    while Q[0]<=cut:
        x=heappop(Q)
        w,d=S.pop(x)
        p=largest(x)
        y=x+1+x//p
        if y not in S:heappush(Q,y)
        if y not in S or S[y][0]>w:S[y]=(w,d+1)
        i+=1
        if i%500000==0:print('step',i,len(S),Q[0],perf_counter()-t,flush=True)
    print('out',i,sorted(S.items()),perf_counter()-t,flush=True)
    return S
def initial():
    t=perf_counter()
    S=seeds(10**11)
    print('built',len(S),perf_counter()-t,flush=True)
    assert len(S)==1458900
    T=walk(S,10**13)
    assert sorted(T)==list(map(int,Path('wide-state.txt').read_text().split()))
def final():
    S={v:(v,0) for v in map(int,Path('wide-state.txt').read_text().split())}
    T=walk(S,10**15)
    assert sorted(T)==list(map(int,Path('nine-state.txt').read_text().split()))
if __name__=='__main__':initial()
