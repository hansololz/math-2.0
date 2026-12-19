"""Find additional positive two-divisor witnesses at specified exponents.
Use tail_front.cu only for discovery. A separate check reads the results.
"""
from datetime import datetime
from math import gcd
from sys import argv
from time import monotonic, sleep
import ctypes as c
from hashlib import sha256
import json

from followup_count import collect,added,guard
from recovered_limit import terms,maximal
from check_front import operands
from check_tails101 import CASES
from check14243 import split
from prime_screen import Device, U, S, idle
from stream_records import records, WORK, HERE, B
from wide import value, CACHE


def target_terms():
    a,_=terms(5)
    prior=operands(False)
    assert all(a[d]==prior[d] for d in a.keys()&prior.keys())
    a.update(prior)
    return a


def eligible(top,groups,extra,start=101):
    rows=[]
    for (m,p),tests in groups.items():
        mask=bytearray([1])*(top+1)
        for r,t in tests|extra[m,p]:
            if r<=top:
                mask[r::t]=bytes(1+(top-r)//t)
        rows.extend((p,k,m) for k,x in enumerate(mask) if x and k>=start)
    return sorted(rows)


def find(rows,end,step=4096,pilot=64):
    assert rows==sorted(rows) and 165<=end<2**32 and step>0
    assert 0<len(rows)*max(step,pilot)<2**32 and 0<pilot<=end-100
    guard()
    assert idle()
    start=monotonic()
    g=Device()
    try:
        capacity=131072
        code=f'#define MAX_HITS {capacity}\n'+(HERE/'tail_front.cu').read_text(encoding='ascii')
        f=g.build(code,'find_tail')
        params=(U*(3*len(rows)))(*(a for row in rows for a in row))
        src=g.alloc(c.sizeof(params))
        g.call('cuMemcpyHtoD_v2',src,params,S(c.sizeof(params)))
        assert len(rows)<=capacity
        out=g.alloc(4*(2*capacity+1))

        def batch(low,n):
            guard()
            g.call('cuMemsetD32_v2',out,U(0),S(1))
            g.launch(f,((n+255)//256,1,1),[U(low),U(n),U(len(rows)),src,out])
            cnt=U()
            g.call('cuMemcpyDtoH_v2',c.byref(cnt),out,S(4))
            if cnt.value>capacity:
                assert n>1
                return batch(low,n//2)+batch(low+n//2,n-n//2)
            raw=(U*(1+2*cnt.value))()
            g.call('cuMemcpyDtoH_v2',raw,out,S(c.sizeof(raw)))
            assert raw[0]==cnt.value
            return [(raw[2*j+1],raw[2*j+2]) for j in range(raw[0])]

        sample=sorted(batch(101,pilot))
        middle=monotonic()
        assert sample==[(j,e) for j,(p,k,m) in enumerate(rows) for e in range(101,101+pilot)
                          if m*pow(p,k,e)%e==1]
        print('Cases',len(rows),'matches',len(sample),'pilot GPU',middle-start,
              'CPU',monotonic()-middle,flush=True)
        assert middle-start<monotonic()-middle
        answers=[]
        for low in range(2,end+1,step):
            for _ in range(30):
                if idle():
                    break
                guard()
                sleep(0.5)
            else:
                raise TimeoutError('GPU safety stop')
            answers.extend(batch(low,min(step,end+1-low)))
        print('Divisibilities',len(answers),'wall',round(monotonic()-start,2),flush=True)
        return sorted(answers,key=lambda r:r[::-1])
    finally:
        g.close()


def period(e,p):
    t=e
    for q in split(e):
        t=t//q*(q-1)
    assert pow(p,t,e)==1
    for q in split(t):
        while t%q==0 and pow(p,t//q,e)==1:
            t//=q
    return t


def search(top,end,rows,a,cases,stem):
    assert 100<top<=50000 and 1000<=end<=50000000
    pairs=find(rows,end)
    ds={(m,p):maximal(sorted(d for d in a if d>1 and m*p**k%d==0))
        for (m,p),k in cases.items() if m!=1587}
    refs=records('verification')
    block=-1
    certified={}
    for i,e in pairs:
        p,k,m=rows[i]
        assert 1<e<=end and m*pow(p,k,e)%e==1
        j=(e-1)//B
        if j!=block:
            guard()
            buf=(CACHE/f'{j:05d}.bin').read_bytes()
            assert sha256(buf).hexdigest()==refs[j]['sha256']
            block=j
        x=value(buf,e)
        for d in ds[m,p]:
            if gcd(a[d],x)>1:
                t=period(e,p)
                certified.setdefault((m,p,k%t,t),(d,e,k))
                break
    data='m,p,r,t,d,e,k\n'
    seen={}
    for key in sorted(certified,key=lambda z:(z[0],z[1],z[3],z[2])):
        m,p,r,t=key
        s=seen.setdefault((m,p),set())
        if any(t%h==0 and r%h==b for b,h in s):
            continue
        s.add((r,t))
        data+=','.join(map(str,(*key,*certified[key])))+'\n'
    dest=HERE/f'{stem}-{top}-{end}.csv'
    if not dest.exists():
        with dest.open('x',encoding='ascii',newline='') as out:
            out.write(data)
    assert dest.read_text()==data
    print('Found',len(certified),'retained',sum(map(len,seen.values())))
    print([(m,len(s),round(sum(1/t for _,t in s),5)) for (m,p),s in seen.items()])


if __name__=='__main__':
    assert __debug__
    added.until=datetime.fromisoformat(argv[3])
    top,end=map(int,argv[1:3])
    rows=eligible(top,*collect(False))
    search(top,end,rows,target_terms(),CASES,'joint')
