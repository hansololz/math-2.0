"""Validate stream.jsonl a block at a time, with no dependency on
unverified later terms. Each seed and its terminating block digest must
be linked by stream_records.py. The lower operands are authenticated
against the previously checked prefix, identical for both algorithms.

Use bench or give a half-open block interval, a UTC time limit and
optionally a stride in groups of 12 blocks, for independent workers.
"""
import ctypes as c
from array import array
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from struct import unpack_from
from sys import argv,byteorder
from time import monotonic,process_time,sleep
import json

from memory_guard import check_memory
from stream import Operands,B,WORK,LEDGER,START,MAX
from power_sieve import power_candidate,test
from wide import P,U,address,elapsed

UTC=timezone.utc
TARGETS=(502_870_481,536_870_912)


class Review:
    def __init__(self,guard,*,maximum=MAX,library='auditstream537.dll',
                 targets=TARGETS,operands=None):
        self.guard=guard
        self.targets=targets
        self.lib=c.CDLL(str(WORK/library))
        self.batch_filter=None
        long_screen=library=='auditstream40960.dll'
        digits=1280 if long_screen else 1024
        if long_screen or hasattr(self.lib,'filter_digits'):
            assert self.lib.filter_digits()==digits
        self.digits=digits
        self.lib.review.argtypes=[U,P,P,U,P,U,P,P,c.c_size_t,P,c.c_size_t,P]
        primes=[]
        for i in range(2,max(23300,isqrt(maximum*B)+200)+1):
            if all(i%d for d in range(2,isqrt(i)+1)):
                primes.append(i)
        self.primes=(U*len(primes))(*primes)
        low=[q for q in primes if q<=1024]
        self.small=(U*len(low))(*low)
        rules=[]
        for e in primes:
            if e>(4100 if long_screen else 3000):
                break
            row=[e]
            # Higher test primes avoid frequent x = 1 mod ell among
            # prime-index terms. Each modulus is certified by trial division.
            j=30000//e
            while len(row)<15:
                j+=1
                ell=e*j+1
                assert ell<2**20
                if all(ell%d for d in range(2,isqrt(ell)+1)):
                    row.extend((ell,j))
            assert len(row)<=15
            rules.extend(row+[0]*(15-len(row)))
        self.rules=(U*len(rules))(*rules)
        weights=array('I')
        for m in [p*p for p in low]+[rules[i+j] for i in range(0,len(rules),15)
                                    for j in range(1,15,2)]:
            assert 0<=m<2**20
            if m:
                w=1
                for _ in range(digits):
                    weights.append(w)
                    w=(w<<32)%m
            else:
                weights.extend(array('I',[0])*digits)
        assert byteorder=='little' and weights.itemsize==4
        self.weights=weights
        self.lib.filter_index.argtypes=[P,c.c_size_t,P,U,P,U,P]
        self.args=(self.small,len(low),self.rules,len(rules)//15,weights.buffer_info()[0])
        for base in (2,3,1019,1031,65537,2**127-1):
            for k in (2,3,5,53,131,1031):
                x=base**k
                raw=x.to_bytes((x.bit_length()+7)//8,'little')
                assert self.lib.filter_index(raw,len(raw),*self.args)==1
        self.work=(U*(12*B))()
        self.events=(U*(B+4))()
        self.special={}
        for p in primes:
            q,j=p*p,2
            while q<=maximum*B:
                if q>(START-3)*B:
                    self.special.setdefault((q-1)//B,[]).append((p,j))
                q*=p
                j+=1
        self.z=operands if operands is not None else Operands((maximum+1)//2,guard)

    def block(self,i,seed,expected):
        t,cpu=monotonic(),process_time()
        self.z.prepare(i)
        cap=expected['bytes']
        check_memory(cap)
        data=bytearray(cap)
        ptr,sizes=self.z.views
        code=self.lib.review(i,ptr,sizes,len(ptr),self.primes,len(self.primes),
                             self.work,seed,len(seed),address(data),len(data),self.events)
        if code:
            raise ArithmeticError(('auditstream',i,code))
        assert unpack_from('<I',data,4*B)[0]==len(data)
        digest=sha256(data).hexdigest()
        assert digest==expected['sha256']
        replay=monotonic()-t

        def term(buf,n):
            a,b=unpack_from('<II',buf,4*((n-1)%B))
            assert 4*(B+1)<=a<b<=len(buf)
            return int.from_bytes(buf[a:b],'little')

        end=(i+1)*B
        u,v,n,reset=self.events[:4]
        assert i*B<n<=end
        gap=term(data,n)-(int.from_bytes(seed,'little') if n==i*B+1 else term(data,n-1))
        last=term(data,end)
        values={k:hex(term(data,k)) for k in self.targets if i*B<k<=end}
        families=[]
        residues=[]
        for p,j in self.special.get(i,[]):
            y=term(data,p**j)
            x=term(self.z.raw[0],p-1)
            families.append([p,j,gcd(x,y%x)])
            residues.append(y%x)
        check=dict(end=end,sha256=digest,primes=u,squares_tested=v,resets=reset,
                   min_index=n,min_gap=hex(gap),gap_bits=gap.bit_length(),
                   jumps=[],powers=[],bits=last.bit_length(),families=families)
        for key in check:
            assert check[key]==expected[key],(i,key)
        assert expected['special']=={str(k):v for k,v in values.items()}
        assert last==int.from_bytes(bytes.fromhex(expected['last']),'little')
        assert v==sum(j==2 for p,j in self.special.get(i,[]))
        test_indices=self.events[4:4+u+v]
        assert test_indices==sorted(set(test_indices))
        address0=address(data)
        checked=0
        flags=None
        if self.batch_filter is not None:
            self.guard()
            flags=self.batch_filter(data,test_indices,i)
            assert len(flags)==len(test_indices)
        for j,q in enumerate(test_indices):
            if j%1024==0:
                self.guard()
            assert i*B<q<=end
            l,r=unpack_from('<II',data,4*((q-1)%B))
            assert 4*(B+1)<=l<r<=len(data)
            if not (flags[j] if flags is not None else
                    self.lib.filter_index(address0+l,r-l,*self.args)):
                continue
            checked+=1
            if power_candidate(term(data,q)) is not None:
                raise ArithmeticError(('power',q))
        check['fallback']=checked
        check['residues']=residues
        check['seed']=sha256(seed).hexdigest()
        check['last']=sha256(bytes.fromhex(expected['last'])).hexdigest()
        check['special']={str(k):v for k,v in values.items()}
        return check,round(replay,2),elapsed(t,cpu)


def main(stage,start,stop,deadline,stride):
    if not __debug__ or stage not in ('bench','auditstream'):
        raise ValueError
    assert START<=start<stop<=MAX and 1<=stride<=4
    t,cpu=monotonic(),process_time()

    def guard():
        check_memory()
        if datetime.now(UTC)>=deadline or (WORK/'pause-audit').exists():
            raise TimeoutError

    guard()
    test()
    dest=WORK/f'audit-{start}-{stop}-{stride}.jsonl'
    todo=[i for i in range(start,stop) if ((i-start)//12)%stride==0]
    done=[] if not dest.exists() else [json.loads(x) for x in dest.read_text().splitlines()]
    assert [r['end'] for r in done]==[(i+1)*B for i in todo[:len(done)]]
    review=Review(guard)
    guard()
    print('Prefix ready',stage,start,stop,stride,len(done),elapsed(t,cpu),flush=True)
    old=review.z.old
    rows=[]
    # Read only complete newline-terminated records as the other pass advances.
    with LEDGER.open('rb') as f:
        for i in ([START-1,START,START+1] if stage=='bench' else todo[len(done):]):
            while i>=START+len(rows):
                guard()
                pos=f.tell()
                line=f.readline()
                if not line.endswith(b'\n'):
                    f.seek(pos)
                    print('Waiting for block',i,'at',datetime.now(UTC).isoformat(timespec='seconds'),flush=True)
                    sleep(12)
                else:
                    r=json.loads(line)
                    assert r['end']==(START+len(rows)+1)*B
                    rows.append(r)
            guard()
            a=rows[i-START-1] if i>START else old[i-1]
            b=rows[i-START] if i>=START else dict(old[i],special={})
            seed=bytes.fromhex(a['last'])
            out,wall,status=review.block(i,seed,b)
            if stage=='auditstream':
                with dest.open('a',encoding='ascii',newline='') as d:
                    d.write(json.dumps(out,separators=(',',':'))+'\n')
            print(datetime.now(UTC).isoformat(timespec='seconds'),stage,out['end'],
                  out['bits'],out['primes'],out['squares_tested'],'replay',wall,
                  status,elapsed(t,cpu),flush=True)
    print('Done',stage,stop*B,elapsed(t,cpu),flush=True)


if __name__=='__main__':
    main(argv[1],int(argv[2]),int(argv[3]),datetime.fromisoformat(argv[4]),
         int(argv[5]) if len(argv)>5 else 1)
