"""Additional small divisor controls on the 108 fixed one-variable cases.
Use gpu with a UTC cutoff for new segments, then check to audit the
local ledger and report the first unavailable divisors. cpu uses an
independent segmented sieve for the full calculation.
"""
from array import array
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt,prod
from sys import argv,byteorder
from time import monotonic
import ctypes as c
import json

from archive_summary import prime_counts
from front_limit import WORK,divisors
from next_limit import STOP,CAP
from memory_guard import check_memory,GIB
from recovered_limit import HERE,terms,inputs

LAST=59**6-1
SIZE=1<<23
BANDS=[(CAP+1,STOP),(STOP+1,LAST)]
FACTORS=[[5888910889,7489473139,8518547003,9511188847],[20911900673]]
LEDGER=WORK/'long-sieve.jsonl'


def guard(until):
    check_memory(2*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def small(top):
    a=bytearray([1])*(top+1)
    for p in range(2,isqrt(top)+1):
        if a[p]:
            a[p*p::p]=bytes(1+(top-p*p)//p)
    return [p for p in range(3,top+1,2) if a[p]]


def cpu(lo,n,ps):
    flags=bytearray([1])*n
    for p in ps:
        if p*p>lo+2*(n-1):
            break
        j=(-lo*pow(2,-1,p))%p
        if j<n:
            flags[j::p]=bytes(1+(n-1-j)//p)
    return [lo+2*i for i,v in enumerate(flags) if v]


class Sieve:
    def __init__(self,ps):
        from prime_screen import Device,idle
        assert idle() and max(ps)<210000
        g=self.g=Device()
        cu=(HERE/'long_sieve.cu').read_text(encoding='ascii')
        self.mark=g.build(cu,'mark')
        self.collect=g.build(cu,'collect')
        self.k=len(ps)
        self.ps=g.alloc(self.k*4)
        self.marked=g.alloc(SIZE//8)
        self.count=g.alloc(4)
        self.values=g.alloc(8*SIZE)
        g.call('cuMemcpyHtoD_v2',self.ps,array('I',ps).tobytes(),c.c_size_t(self.k*4))

    def run(self,lo,n):
        from prime_screen import U,S
        assert 2**32<lo<=LAST and lo%2 and 0<n<=SIZE
        g=self.g
        g.call('cuMemsetD32_v2',self.marked,U(0),S((n+31)//32))
        g.call('cuMemsetD32_v2',self.count,U(0),S(1))
        args=[c.c_uint64(lo),U(n),self.marked]
        g.launch(self.mark,(self.k,1,1),[self.ps,*args])
        g.launch(self.collect,((n+255)//256,1,1),[*args,self.count,self.values])
        nout=U()
        g.call('cuMemcpyDtoH_v2',c.byref(nout),self.count,S(4))
        assert nout.value<=n
        a=array('Q',[0])*nout.value
        if a:
            g.call('cuMemcpyDtoH_v2',c.c_void_p(a.buffer_info()[0]),self.values,S(8*len(a)))
        return a


def control(dev,ps):
    for lo,n in [(2**32+1,10007),(LAST-2*SIZE+1,SIZE)]:
        a=monotonic()
        result=dev.run(lo,n)
        b=monotonic()
        reference=cpu(lo,n,ps)
        tick=monotonic()
        assert sorted(result)==reference
        print('Pilot',lo,n,len(result),'GPU',b-a,'CPU',tick-b,flush=True)
    return b-a<tick-b


def batch(rem,vals):
    hits=[]
    size=1024 if rem.bit_length()>10000 else 256
    for j in range(0,len(vals),size):
        group=vals[j:j+size]
        v=prod(prod(group[i:i+16]) for i in range(0,len(group),16))
        g=gcd(rem,v)
        if g!=1:
            found=[p for p in group if g%p==0]
            assert prod(found)==g
            hits+=found
    return sorted(hits)


def segments(start,stop):
    a=start|1
    while a<=stop:
        n=min(SIZE,(stop-a)//2+1)
        yield a,n
        a+=2*n
    assert a>stop and a-2<=stop


def run(mode,until):
    check_memory(3*GIB)
    _,known=terms(0)
    rows,full=inputs(known,CAP,False)
    assert len(rows)==108 and full.bit_length()==38501
    subset=[(m,p,k) for m,p,k,ds,es in rows if p==59]
    rem59=prod(divisors(m*p**k-1,known,CAP,False)[0] for m,p,k in subset)
    print('Second band',len(subset),'cases',rem59.bit_length(),'bits',flush=True)
    ps=small(isqrt(LAST))
    data=[json.loads(r) for r in LEDGER.read_text().splitlines()] if LEDGER.exists() else []
    pos=0
    dev=None
    if mode=='gpu':
        from prime_screen import idle
        guard(until)
        dev=Sieve(ps)
    try:
        use=dev and control(dev,ps)
        start_time=monotonic()
        for (start,stop),rem,expected in zip(BANDS,[full,rem59],FACTORS,strict=True):
            total=0
            found=[]
            digest=sha256(rem.to_bytes((rem.bit_length()+7)//8,'little')).hexdigest()
            for lo,n in segments(start,stop):
                if mode!='check':
                    guard(until)
                if mode=='cpu' or pos>=len(data):
                    assert mode!='check',('Incomplete',lo)
                    if use and idle():
                        vs=dev.run(lo,n)
                        if pos%64==0:
                            assert sorted(vs)==cpu(lo,n,ps)
                    else:
                        vs=cpu(lo,n,ps)
                    hits=batch(rem,vs)
                    row=[lo,n,digest,len(vs),hits]
                    del vs
                    if pos==len(data):
                        with LEDGER.open('a',encoding='ascii',newline='') as f:
                            f.write(json.dumps(row)+'\n')
                        data.append(row)
                    else:
                        assert data[pos]==row
                l,r,h,v,extra=data[pos]
                assert (l,r,h)==(lo,n,digest) and 0<=v<=n
                assert all(lo<=p<lo+2*n and rem%p==0 and
                           all(p%j for j in range(2,isqrt(p)+1)) for p in extra)
                total+=v
                found+=extra
                pos+=1
                if pos%40==0 and mode!='check':
                    print(pos,lo+2*n-2,total,found,'seconds',round(monotonic()-start_time,2),flush=True)
            print('Band',start,stop,'count',total,'factors',found,flush=True)
            assert found==expected
            assert total==prime_counts(stop)[0]-prime_counts(start-1)[0]
        assert pos==len(data)
    finally:
        if dev:
            dev.g.close()


if __name__=='__main__':
    assert __debug__ and byteorder=='little' and argv[1] in ('check','gpu','cpu')
    run(argv[1],None if argv[1]=='check' else datetime.fromisoformat(argv[2]))
