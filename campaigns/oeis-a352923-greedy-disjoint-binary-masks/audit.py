"""Compare the two independent enumerations and check aggregate identities.

Read from the campaign folder. Also works with the programs still running.
Usage: project Python audit.py MIN_TRIE MIN_BRACKET
"""
from collections import Counter,defaultdict
from pathlib import Path
import re
import sys


def lines(name):
    b=Path(__file__).with_name(name).read_bytes()
    return b.decode('utf-16' if b.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()


def named(l):
    return {k:int(v) for k,v in re.findall(r'(\w+)=(-?\d+)',l)}


def profiles(suffix=''):
    trie={}; multiple=defaultdict(dict); surplus={}; row=defaultdict(dict)
    for l in lines('rows31'+suffix+'.txt'):
        if l.startswith('row '):
            n,q,B,T,I,H,E=map(int,l.split()[1:])
            assert q not in row[n]
            row[n][q]=(B,T,I,H,E)
        if l.startswith('multiple '):
            n,q,i,r,x,y=map(int,l.split()[1:])
            assert q not in multiple[n]
            multiple[n][q]=(i,r,x,y)
        if l.startswith('surplus '):
            a=named(l)
            surplus[a['n']]=a
        if l.startswith('n='):
            a=named(l)
            trie[a['n']]=a
    bracket={}; pair=defaultdict(Counter); first={}
    for l in lines('bracket30'+suffix+'.txt'):
        if l.startswith('pair '):
            n,q,h,c=map(int,l.split()[1:])
            assert not pair[n][q,h] and c>0
            pair[n][q,h]=c
        if l.startswith('first '):
            k,i,x=map(int,l.split()[1:])
            assert k not in first and x.bit_count()==k
            first[k]=(i,x)
        if l.startswith('n='):
            a=named(l)
            bracket[a['n']]=a
    return trie,multiple,surplus,row,bracket,pair,first


def audit(a=1,b=1,suffix=''):
    trie,multiple,surplus,row,bracket,pair,first=profiles(suffix)
    if suffix:
        old=profiles()
        for ix,tab in enumerate([trie,multiple,surplus,row,bracket,pair,first]):
            stop=min(max(old[0]),max(trie)) if ix<4 else min(max(old[4]),max(bracket))
            for n in range(1,stop+1):
                assert old[ix].get(n)==tab.get(n), ('restart differs',ix,n)
        print('restart matched original through',min(max(old[0]),max(trie)),min(max(old[4]),max(bracket)))
    assert set(trie)==set(range(1,max(trie)+1)) and max(trie)>=a
    assert set(bracket)==set(range(1,max(bracket)+1)) and max(bracket)>=b
    assert max(bracket)<=max(trie)
    print('n s m p maximum b_odd R E_odd longDrops weightedFlow checked')
    for n,t in trie.items():
        N=1<<n
        s,m,p=t['s'],t['m'],t['p']
        assert max(m,p)>=n and p>=n and min(m,p)>=n-1 and p!=m
        v=surplus[n]
        assert v['lo']==0 and v['negativeReturns']==0
        assert v['final']==(1<<p)-N
        mult=multiple[n]
        assert all(q in mult for q in range(1,p)) and p not in mult
        if n>=2:
            assert mult[m][:2]==(s-1,1) and mult[m][3]==N-1
        last_r=N
        slots=row[n]
        for q,(i,r,x,y) in mult.items():
            assert (q*N&x)==(q*N&y)==0 and y<N and i<s
            assert 0<r<last_r
            last_r=r
            assert slots[q][2]>0
        assert {q for q in slots if slots[q][2]}==set(mult)
        assert slots[1][0]==N//2 and slots[p][0]==1
        assert sum(t[2] for t in slots.values())==N//2-1
        out=Counter()
        into=Counter()
        checked=n in bracket
        short_B=[];short_R=[];odd_E=[];cost=0
        if checked:
            c=bracket[n]
            assert all(t[k]==c[k] for k in ['n','s','m','p'])
            assert first[n]==((s,N-1) if n!=3 else (14,14))
            assert N<=c['mex']<=t['max']+1
            raw=drops=0
            for (q,h),num in pair[n].items():
                assert q in slots and h in slots and q>=1 and h>=1
                raw+=num*((1<<h)-(1<<q))
                drops+=num*(h+2-(q%2)<q)
                out[q]+=num
                into[h]+=num
            assert raw==c['raw'] and drops==c['longDrops']
            assert sum(out.values())==c['exact']
        total=0
        for q in range(max(slots),0,-1):
            B,T,I,H,E=slots.get(q,(0,)*5)
            D=slots.get(q+1,(0,)*5)[0]
            assert min(B,T,I,H,E)>=0 and sum([T,D])<=B and H<=I
            assert I==D+E and B==2*D+T-H+E
            total+=I+(q==p)
            if q<=n:
                if q%2 and B<(1<<(n-q)):short_B.append(q)
                if total<(1<<(n-q)):short_R.append(q)
            if E and q%2:odd_E.append(q)
            cost+=E<<q
            if checked:
                assert T==out[q]+(q==p) and H==into[q]
        assert total==N//2
        if checked:
            assert raw==cost+(1<<p)-N
        print(n,s,m,p,t['max'],short_B,short_R,odd_E,
              drops if checked else '-',raw if checked else '-',int(checked))
    print('complete',max(trie),'paired',max(bracket))


if __name__=='__main__':
    audit(*map(int,sys.argv[1:3]),*sys.argv[3:])
