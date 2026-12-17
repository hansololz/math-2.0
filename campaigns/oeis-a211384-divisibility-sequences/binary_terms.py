"""Fetch authenticated terms needed for the moduli in binary_filter.py.
Append only new terms, grouping by block. Pilot uses four high upper bounds.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from math import lcm
from sys import argv
from time import monotonic, process_time
from collections import defaultdict
import json

from binary_filter import archive, PS, N, B, WORK, UTC, lines
from memory_guard import GIB, check_memory
from twin import Lower, OUT, LEDGER
from wide import reblock, elapsed, value

RESULT=WORK/'binary-terms.jsonl'
PILOT=[2145553410,2144802660,2146223310,2145031980]


def factors(n):
    assert 1<n<N
    a=[]
    for p in PS:
        if p*p>n:
            break
        if n%p==0:
            a.append(p)
            while n%p==0:
                n//=p
    if n>1:
        a.append(n)
    return a


def load(rows):
    values={}
    if RESULT.exists():
        for rec in lines(RESULT):
            i=rec['i']
            assert rec['hash']==rows[i]['sha256']
            for n,x in rec['values']:
                assert (n-1)//B==i and n not in values
                values[n]=int(x,16)
        assert RESULT.read_bytes().endswith(b'\n')
    return values


class Source(Lower):
    def __init__(self,rows,guard):
        prev=list(lines(LEDGER))+[r for r,_ in lines(OUT)]
        super().__init__(10740,guard,extra_rows=prev,library='wide1074.dll')
        assert len(rows)==len(self.old)==10740
        assert all(r['sha256']==rows[i]['sha256'] and r['end']==(i+1)*B
                   for i,r in enumerate(self.old[500:],500))
        self.rows=rows

    def get(self,i,pool):
        self.guard()
        if i<500:
            return self.raw[i]
        if i<1343:
            return self.produce(i)
        view=self.ready(i,pool)
        seed=bytes.fromhex(self.old[i-1]['last'])
        expected=self.rows[i]
        if 'seed' in expected:
            assert sha256(seed).hexdigest()==expected['seed']
        buf,r=reblock(self.lib,i,view.views,self.s,seed,0,int(expected['bytes']))
        assert r['sha256']==expected['sha256']
        return buf


def fetch(needed,deadline):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    rows,_=archive()
    values=load(rows)
    need=defaultdict(list)
    for n in sorted(set(needed)-values.keys()):
        assert 1<=n<N//2
        need[(n-1)//B].append(n)
    if not need:
        return values
    print('Missing',sum(map(len,need.values())),'terms in',len(need),'blocks',flush=True)
    z=Source(rows,guard)
    print('Prefix ready',elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as pool:
        for j,i in enumerate(sorted(need,reverse=True),1):
            guard()
            buf=z.get(i,pool)
            rec=dict(i=i,hash=rows[i]['sha256'],values=[])
            for n in need[i]:
                values[n]=value(buf,n)
                rec['values'].append([n,hex(values[n])])
            del buf
            with RESULT.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(rec,separators=(',',':'))+'\n')
            if j==1 or j%5==0 or j==len(need):
                print(datetime.now(UTC).isoformat(timespec='seconds'),j,'of',len(need),
                      'through block',i,elapsed(start,cpu),flush=True)
    return values


def main(mode,deadline):
    if mode=='pilot':
        cases=PILOT
    elif mode=='pilot59':
        cases=[1674923250,1675454550,1675193520,1675017960]
    elif mode=='reset59':
        cases=[n for r in lines(WORK/'binary-filter-34590-16755.jsonl')
               for n,b in r['pairs'] if b>=34784 and n<=1674710730]
        assert len(cases)==6 and max(cases)==1674710730
    else:
        # Optional inclusive cutoff on the upper exponent and the index.
        # Restrict this pass to complete records in the named ledger.
        name,*bounds=mode.split(':')
        size,low=map(int,bounds or [0,0])
        cases=[n for r in lines(WORK/name) for n,b in r['pairs'] if b>=size and n>=low]
    need={n//p for n in cases for p in factors(n)}
    vals=fetch(need,deadline)
    peaks=sorted((lcm(*(vals[n//p] for p in factors(n))).bit_length(),n) for n in cases)
    print('Done',len(peaks),'moduli, peaks',peaks[-10:],
          'last',sorted(peaks,key=lambda t:t[1])[-10:])


if __name__=='__main__':
    if not __debug__:
        raise ValueError
    main(argv[1],datetime.fromisoformat(argv[2]))
