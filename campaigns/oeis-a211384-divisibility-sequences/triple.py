"""Three-modulus certificate at N=83*59^4. Require assertions.

Run with a UTC cutoff after stream_records.py --match. The --pilot
mode reads provisional prefix data. No certificate export in pilot mode.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,lcm,isqrt,prod
from pathlib import Path
from sys import argv
import json

from gap_bound import neighbors
from memory_guard import check_memory
from stream import Operands, B, WORK, LEDGER, START, MAX, reblock, value
from stream_records import lines,records

N=83*59**4
Q=(N-1)//2
S=5029*B
SCRATCH=WORK/'triple-input.json'
FILE=Path(__file__).with_name('triple.json')
UTC=timezone.utc


def inputs(deadline,pilot):
    def guard():
        check_memory(2<<30)
        if datetime.now(UTC)>=deadline or (WORK/'pause-triple').exists():
            raise TimeoutError

    guard()
    later=list(lines(LEDGER))[:S//B-START]
    rows=records('verification')+records('wide')+records('wide-extra')
    if not pilot:
        full=rows+records('stream')[:len(later)]
        assert all(r['sha256']==a['sha256'] for r,a in zip(later,full[START:],strict=True))
    rows+=later
    assert len(rows)*B==S and S<N<2*S
    assert all(int(r['end'])==(i+1)*B for i,r in enumerate(rows))
    bits=[1]+[int(r['bits']) for r in rows]
    assert bits==sorted(bits)
    z=Operands(MAX,guard,library='wide1074.dll')
    def term(n):
        guard()
        i=(n-1)//B
        if i<500:
            return value(z.raw[i],n)
        assert 1343<=i<START
        z.prepare(i)
        seed=bytes.fromhex(z.old[i-1]['last'])
        raw,row=reblock(z.lib,i,z.views,z.s,seed,1,int(rows[i]['bytes']))
        assert row['sha256']==rows[i]['sha256']
        return value(raw,n)

    def prime(p):
        return p>1 and all(p%d for d in range(2,isqrt(p)+1))
    ps=(2,5,7,897983)
    rs=(3,17,1289,15299)
    assert N==1+2*Q and N-2==prod(rs) and N-3==16*prod(ps)
    assert all(prime(p) for p in (59,83,Q,*ps,*rs))
    c=lcm(term(59**4),term(83*59**3))
    a=int(later[-1]['special'][str(Q)],16)
    d=lcm(term(2),a)
    f=lcm(a-1,*(term((N-3)//p) for p in ps[1:]))
    # At N-2, charge only the intersection with the largest cofactor.
    t=sum(bits[((N-2)//p+B-1)//B] for p in rs)
    t-=sum(bits[(N-2)//(3*p*B)]-1 for p in rs[1:])
    assert 2**t+d<=2**19805
    assert gcd(c,d)==1
    print('C D F bits',*(v.bit_length() for v in (c,d,f)),'local exponent',t,flush=True)
    return c,d,f


def find(c,d,f,H,U):
    # First choose h, r with rF - hCD small and positive.
    M=c*d
    j=(f.bit_length()-H.bit_length()+U.bit_length()-M.bit_length())//2
    if j<=0 or H*(1<<j)>=f:
        return
    _,_,r,h,s=neighbors(f,M,1<<j)
    if not h or h*M*H+s*U>=M*f:
        return
    # Scale that small residue while reducing a mod C, keeping it positive.
    a=(r*pow(d,-1,c))%c
    mmax=M*f//(2*(h*M*H+s*U))
    if not mmax or not a:
        return
    _,_,_,m,b=neighbors(c,c-a,mmax)
    if not m:
        return
    h,s,r=m*h,m*s,m*r
    assert 0<b<c and (b*d-r)%c==0 and r*f==h*M+s
    G=(M*f-1-h*M*H-s*U)//(b*d*f)
    assert b*d*f*G+h*M*H+s*U<M*f
    ell=(b*d-r)//c
    assert ell>=0 and b*d*f==h*c*d+s+ell*c*f
    return b,h,s,ell,G


def main():
    if not __debug__:
        raise ValueError
    pilot='--pilot' in argv
    if '--cached' in argv:
        assert pilot
        c,d,f=(int(v,16) for v in json.loads(SCRATCH.read_text()))
    else:
        c,d,f=inputs(datetime.fromisoformat(argv[1]),pilot)
        if not SCRATCH.exists():
            SCRATCH.write_text(json.dumps(list(map(hex,(c,d,f)))),encoding='ascii')
        assert [c,d,f]==[int(v,16) for v in json.loads(SCRATCH.read_text())]
    H,U=1<<19805,1<<28500
    k,h,s,ell,g=find(c,d,f,H,U)
    assert k*d*f*g+h*c*d*H+s*U<c*d*f
    print('U exponent',28500,'gap >',g,'bits',g.bit_length(),flush=True)
    if not pilot:
        ledgers=[list(lines(WORK/f'triple-{mode}-28470.jsonl'))
                 for mode in ('sieve','support')]
        end=(N-2)//B+1
        assert all(len(v)==end-S//B for v in ledgers)
        for i,(a,b) in enumerate(zip(*ledgers,strict=True),S//B):
            assert a['i']==b['i']==i and a['goal']==b['goal']==28470
            assert a['count']==b['count'] and a['sha256']==b['sha256']
            assert a['bits']==b['bits'] and max(a['peak'],b['peak'])<28470
        out=dict(zip(('C','D','F','k','h','s','l','G'),map(hex,(c,d,f,k,h,s,ell,g))))
        out['refined']=sum(a['count'] for a in ledgers[0])
        out['digest']=sha256(b''.join(bytes.fromhex(a['sha256']) for a in ledgers[0])).hexdigest()
        out['bits']=ledgers[0][0]['bits']
        if '--write' in argv and not FILE.exists():
            with FILE.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(out,indent=2)+'\n')
        assert json.loads(FILE.read_text())==out
        print('Verified',FILE.name)


if __name__=='__main__':
    main()
