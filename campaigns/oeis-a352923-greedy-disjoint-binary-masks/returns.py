"""Fixed low priority on returns selected by the mode. Not the OEIS path."""
from math import factorial
import sys
from tie_scan import kernel, Device, order, U, S
from time import perf_counter


def replay(n, rank, mode):
    N = 1 << n
    A = set()
    x = 0
    alts = []
    perm = order(n,rank)
    f = {}
    for s in range(20*N):
        assert x not in A
        A.add(x)
        w = 0
        while w in A:
            w = ((w | x)+1) & ~x
        if x == N-1:
            return prev//N, w//N, s, alts
        v = w
        if x>=N and w<N and ((x%N == 0 and mode&1) or (x%N != 0 and mode&2)):
            # Independent reference. Enumerate unused compatible numbers.
            v = min((y for y in range(N) if y not in A and not x&y and
                     (not mode&4 or w.bit_length()==y.bit_length())),
                    key=lambda y:tuple((y>>i)&1 for i in perm))
        if v != w:
            alts.append((s,x,w,v))
        assert not x&v
        for i in range(v.bit_length()):
            if v>>i&1:
                assert v-(1<<i) in A
        f[x]=v
        prev, x = x, v
    raise ArithmeticError('incomplete control')


def main(lo, hi, cap, *modes):
    assert 3<=lo<=hi<=12 and cap>0
    d=Device()
    t0=perf_counter()
    try:
        batch=8192
        seen=d.alloc(8*batch*(1<<hi))
        out=d.alloc(8*batch)
        for mode in modes:
            test={1:'((x&M)==0)',2:'((x&M)!=0)',3:'true'}[mode&3]
            code=kernel.replace('x>=N && v>=N','x>=N && v<N && '+test)
            if mode&4:
                code=code.replace('            for(unsigned k=0;k<n;k++){', r"""
            if(alt) {
                // Retain the shortest binary length. A required leading bit
                // cannot be dropped by any of the later priority choices.
                for(unsigned b=N>>1;b;b>>=1) {
                    if((v&b)==0)continue;
                    if(seen[((v-b)>>5)*count+t]&(1u<<((v-b)&31)))break;
                    v-=b;
                }
            }
            for(unsigned k=0;k<n;k++){""")
            fn=d.build(code,'perturb')
            for n in range(lo,hi+1):
                limit=min(factorial(n),cap)
                start=perf_counter()
                last=start
                worst=(100,0,0,0,0)
                for off in range(0,limit,batch):
                    assert perf_counter()-t0<1200
                    cnt=min(limit-off,batch)
                    r=(U*(2*cnt))()
                    d.call('cuMemsetD32_v2',seen,U(0),S(2*cnt*(1<<n)))
                    d.call('cuMemsetD32_v2',out,U(0),S(2*cnt))
                    d.launch(fn,((cnt+255)//256,1,1),[U(n),U(off),U(cnt),seen,out])
                    import ctypes as C
                    d.call('cuMemcpyDtoH_v2',C.byref(r),out,S(8*cnt))
                    assert min(r[:cnt])>0
                    for j in range(cnt):
                        m,p=divmod(r[j],64)
                        worst=min(worst,(max(m,p),off+j,m,p,r[j+cnt]))
                        if not off and j==1:
                            assert (m,p,r[j+cnt])==replay(n,j,mode)[:3]
                    if worst[0]<n:
                        break
                    if perf_counter()-last>90:
                        print('checkpoint',mode,n,off+cnt,worst,flush=True)
                        last=perf_counter()
                print('mode',mode,'n',n,'tested',off+cnt,'worst',worst,'seconds',round(perf_counter()-start,3),flush=True)
                if worst[0]<n:
                    found=replay(n,worst[1],mode)
                    assert found[:3]==worst[2:]
                    print('witness',order(n,worst[1]),len(found[3]),found[3][:4],flush=True)
                    break
    finally:
        d.close()


if __name__=='__main__':
    main(*map(int,sys.argv[1:]))
