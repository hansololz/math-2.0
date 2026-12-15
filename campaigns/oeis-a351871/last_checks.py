"""Final independent checks on logged cycle witnesses and exhaustions. Run from this folder."""
from pathlib import Path
from math import gcd
from peaks_check import verify

def lines(file):
    raw=Path(file+'.txt').read_bytes()
    return [s.split() for s in raw.decode('utf16' if raw[:2]==b'\xff\xfe' else 'utf-8-sig').splitlines() if s.strip()]

def step(x,y):
    d=gcd(x,y)
    return y,d+x//d+y//d

def check_cycles():
    rows=lines('boundedcycles')
    assert rows[-1][0]=='done'
    H,N,E=map(int,rows[-1][1:4])
    assert H==120000 and N==H*(H-1)//2-((H+1)//2)*(((H+1)//2)-1)//2
    seen=set()
    for row in rows:
        if row[0]!='cycle':continue
        p,x,y,h=map(int,row[1:])
        start=(x,y)
        orbit=[]
        for i in range(p):
            assert (x,y) not in seen and (x%2==0 or y%2==0)
            seen.add((x,y))
            orbit.append(x)
            x,y=step(x,y)
        assert (x,y)==start and max(orbit)==h<=H
        print('cycle',p,start,h,orbit)
    assert len(seen)==56
    print('verified mixed count',N,'logged steps',E)

def check_heights():
    verify()
    rows=lines('peaks')
    audit=lines('auditodd')
    assert len(rows)>=len(audit)>0
    for i,r in enumerate(audit):
        assert r[0]=='control'
        assert r[1:5]==rows[i][2:3]+rows[i][4:7],(r,rows[i])
    H=int(rows[-1][2])
    J=max(int(r[6]) for r in rows)
    print('control match through',audit[-1][1],'overall',H,'J',J,'finite bound',((H+1)//2+1)*(J+3))

def check_grid():
    from ast import literal_eval
    rows=lines('grid')
    r=' '.join(rows[-2])
    n=int(r.split()[1])
    counts=literal_eval(r[r.index('{'):r.index('}')+1])
    key=literal_eval(' '.join(rows[-1]))
    assert n==4096 and sum(counts.values())==n*n-((n+1)//2)**2
    for (p,start),i in key.items():
        state=start
        seen=set()
        for _ in range(p):
            assert state not in seen
            seen.add(state)
            state=step(*state)
        assert state==min(seen)==start
        print('grid orbit',p,start,counts[i],max(seen)[0])
    assert set(key.values())==set(counts)

if __name__=='__main__':
    assert 597**27*1301**53>1000**80
    check_cycles()
    check_grid()
    check_heights()

