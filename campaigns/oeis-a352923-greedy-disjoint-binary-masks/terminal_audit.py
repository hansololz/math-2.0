"""Compare terminal histories against independently computed row counts."""
from audit import profiles,lines,named
from collections import Counter
import sys

def read(name):
    data={}; rows={}; val=[]
    for s in lines(name):
        if s.startswith('end '):
            n,a,b,*v=map(int,s.split()[1:])
            assert (n,a,b) not in data
            data[n,a,b]=v
        if s.startswith('n='):
            t=named(s)
            rows[t['n']]=t
        if s.startswith('valuation '):
            val.append(s)
    return data,rows,val

def check(name,end):
    tr,m,u,r,*_=profiles('b')
    data,rows,val=read(name)
    gpu={}
    for s in lines('odd-tail22.txt'):
        if s.startswith('tail '):
            n,a,b,v,w,c,g,x,l,j,o=map(int,s.split()[1:])
            assert g==0
            gpu[n,a,b]=[v,w,c,x,l if l<2**32-1 else 0,j if j<2**32-1 else 0,o]
    assert set(rows)==set(range(1,max(rows)+1)) and max(rows)>=end
    for n,t in rows.items():
        assert all(tr[n][k]==t[k] for k in ['n','m','p','s'])
        H=Counter();F=Counter();odd=shape=0
        temporary=0;total=0;oddstrict=0;oddlarge=0
        for (k,a,b),(v,w,c,g,x,l,j,o) in data.items():
            if n!=k:continue
            if a==0:
                assert o==r[n][b][4] and v==0
                F[b]=o
                continue
            assert not a&b and x>>n==a and (l==0)==(c==v) and c<=v and w<=1 and o==0
            if w:
                assert j>>n==a and m[n][b][2]==j
            if n<=22:
                assert gpu[n,a,b][:-1]==[v,w,c,x,l,j]
            H[b]+=v
            total+=v
            temporary+=g
            if b&1:
                if a!=2:odd+=v
                if b>1:oddlarge+=v;oddstrict+=v-c
            if a>2 and ((a+1)&a and (a+2)&(a+1) or a>=(b&-b)):shape+=v
        for b,v in r[n].items():
            assert H[b]==v[3] and F[b]==v[4]
            if n<=22:assert F[b]==sum(z[-1] for (k,a,h),z in gpu.items() if k==n and b==h)
        assert odd==t['odd'] and shape==t['shape'] and temporary>=sum(F.values())
        print(n,total,oddlarge,oddstrict,'holes',temporary,sum(F.values()),'exceptions',odd,shape,t['temporary'],t['gap'])
    print('verified to',max(rows),'valuation exceptions',val)

if __name__=='__main__':check(sys.argv[1],int(sys.argv[2]))
