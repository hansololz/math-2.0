"""Light read-only cross-check of the continuation's linked conclusions.
This checks transcripts and witnesses. It does not redo exhaustive runs.
"""
from pathlib import Path
from math import gcd
from local_words import lap,bad,survive

def lines(name):
    raw=Path(name+'.txt').read_bytes()
    return raw.decode('utf16' if raw.startswith(b'\xff\xfe') else 'ascii').splitlines()

def peak():
    for u,n,s,k in [(1,13323037026,29551402065,332),(11,142078575253,945893415474,340)]:
        for prefix,tag in [('gpu','complete'),('euclid','verified')]:
            line=lines(prefix+'_13_'+str(u))[-1].split()
            assert line[0]==tag and list(map(int,line[1:7]))==[13,u,0,n,s,k]
    assert lines('scale13_audit')[-1]=='complete positions 155402758544 post-peak updates 975447314488'
    print('denominator 13 summaries matched')

def period():
    for w,x,y in [((1,4,3),27,32),((1,3,4),32,27)]:
        a,b,c,d,e,f=lap(w)
        assert (a-d)**2+4*b*c==129
        assert (a*x+b*y+e,c*x+d*y+f)==(x,y)
        assert bad(w)==[2,3]
        assert [survive(w,p) for p in (2,3)]==[(8,True),(9,True)]
        u,v=x,y
        for g in w:
            assert gcd(u,v)==g
            u,v=v,g+(u+v)//g
        assert (u,v)==(x,y)
    print('two positive periodic exceptions verified')

def check_words():
    largest=0
    for name,word,last in [('balanced','213',80),('balanced_crt','213',1000),
                            ('long_control','231'+'211'*5,120)]:
        seen=0
        for line in lines(name):
            if line.startswith('unfinished'):continue
            r=list(map(int,line.split()))
            k=r[0]
            x,y=(r[1],r[2]) if word=='213' else tuple(r[-2:])
            assert min(x,y)>0 and k>0
            for j in range(k):
                assert x%2==y%2==0
                assert (x%3,y%3)==((0,2) if word=='213' else (2,0))
                for letter in word:
                    g=gcd(x,y)
                    assert g==int(letter)
                    x,y=y,(g*g+x+y)//g
            largest=max(largest,k*len(word))
            seen+=1
        assert last==k
        print(name,seen,'successful examples, maximum checked updates',k*len(word))
    assert largest==3000

def graph():
    assert lines('cap_exit')[-1]=='covered 474 cost 1727'
    ct=lines('cap_count')[-1].split()
    assert list(map(int,ct))==[321,996771798371,10**12]
    v=lines('cap_audit')
    assert 'acyclic contracted 510759 maximum remaining edges 395' in v
    assert 'exact power 321 ceil 1e12 norm 996771798140' in v
    assert v[-1].startswith('complete ')
    assert 395+1727+3<3000
    assert 681167**14*6**3>=10**84 and 587148**14*12**3>=10**84
    print('cycle and rational bounds matched')

if __name__=='__main__':
    assert __debug__
    peak()
    period()
    check_words()
    graph()
    print('complete')
