"""GPU check of the first five normalized cut conditions for hard rows.
No floating point. The output is rechecked from scratch and continued on CPU.
"""
from pathlib import Path
import ctypes as C
from math import gcd,prod
from time import monotonic,sleep
import json,os,struct
from band_cuda import Device,U,Q
import audit_sieve

CAP=1000000
CODE=r"""
typedef unsigned long long L;
typedef long long I;
typedef unsigned U;
const L mod3=@MOD3@ULL;
const L mod4=@MOD4@ULL;
const U n=@N@U;
const U s=@S@U;
const U d1=@D1@U,d2=@D2@U,d3=@D3@U,d4=@D4@U,d5=@D5@U;
const int signum=@SIGN@;
const U k=@K@;
// Compute (N^2 / prev) * a modulo remaining product. The remaining
// product is below 2^62. The last factor can be 1.
template<L m,L prev>
__device__ __forceinline__ L mulres(L a) {
    L x=((L)n*n/prev)%m;
    L t=0;
    while(a) {
        if(a&1) { t+=x; if(t>=m) t-=m; }
        x+=x; if(x>=m) x-=m;
        a>>=1;
    }
    return t;
}
// Solve (constpart + signum*coefficient*r) divisible by modulus,
// returning the least positive root or 0 if impossible.
__device__ __forceinline__ U first(L constpart,L coefficient,U modulus,U &step) {
    I a=coefficient%modulus,b=modulus,u=1,v=0;
    while(b) {
        I q=a/b, m=a-q*b, z=u-q*v;
        a=b; b=m; u=v; v=z;
    }
    if(constpart%a) return 0;
    step=modulus/a;
    I t=(I)((constpart/a)%step);
    I r=(-signum*t*u)%step;
    return (U)(r<=0 ? r+step : r);
}
template<L m>
__device__ __forceinline__ L addres(L base,L older,U digit) {
    L t=(older*digit)%m;
    return (base+(signum>0?t:m-t))%m;
}
extern "C" __global__ void cuts(U a0,U amax,U b0,U bmax,U *out) {
    U a=a0+blockIdx.y*d1;
    U b=blockIdx.x*blockDim.x+threadIdx.x+b0;
    if(a>amax || b>bmax || b>s-(k-2)/2) return;
    L I1=(signum>0 ? n+a : n-a)/d1;
    L U2=signum>0 ? (L)n*n/d1+I1*b : (L)n*n/d1-I1*b;
    if(U2%d2) return;
    L I2=U2/d2;
    L A=mulres<mod3,d2>(I1);
    U step3,step4,step5;
    U f=first(A,I2,d3,step3);
    U work=0, cmax=s-a-(k-3)/2, dmax=s-b-(k-4)/2;
    L B=mulres<mod4,d3>(I2);
    if(!f) return;
    for(U c=f;c<=cmax;c+=step3) {
        L I3=addres<mod3>(A,I2,c)/d3;
        U g=first(B,I3,d4,step4);
        if(!g) continue;
        L H=mulres<d5,d4>(I3);
        U emax=s-a-c-(k-5)/2;
        for(U d=g;d<=dmax;d+=step4) {
            if(++work>2000000) {atomicOr(out+1,2U);return;}
            L I4=addres<mod4>(B,I3,d)/d4;
            U h=first(H,I4,d5,step5);
            if(!h) continue;
            for(U e=h;e<=emax;e+=step5) {
                if(++work>2000000) {atomicOr(out+1,2U);return;}
                U j=atomicAdd(out,1U);
                if(j>=1000000) {atomicOr(out+1,1U);return;}
                out[2+5*j]=a;out[3+5*j]=b;out[4+5*j]=c;
                out[5+5*j]=d;out[6+5*j]=e;
            }
        }
    }
}
"""


def five(dev,B,s,k,es,sign,stop,chunk,limit=None):
    N=B*(B+1)
    f=audit_sieve.factors(B)
    f.update(audit_sieve.factors(B+1))
    assert set(f)==set(es)
    D=[prod(p**max(0,sign*es[p]+(2*i+1-k)*e) for p,e in f.items()) for i in range(k)]
    assert D[0]==1 and k>=7 and all(D[i]%D[i-1]==0 for i in range(1,k))
    d=[D[i]//D[i-1] for i in range(1,6)]
    assert all(1<=v<10**9 and N*N%v==0 for v in d)
    m3=prod(d[2:])
    m4=prod(d[3:])
    assert m3<2**62 and 0<s<B<40000 and N+s<2**31
    I1=(N+s)//d[0]
    assert 0<N*N//d[0]-s*I1
    I2=(N*N//d[0]+s*I1)//d[1]
    assert I2*d[1]<2**64-2*d[1] and I2*s<2**64 and m4*s<2**64
    args=dict(N=N,S=s,K=k,MOD3=m3,MOD4=m4,SIGN=sign)
    args.update({'D'+str(i+1):v for i,v in enumerate(d)})
    src=CODE
    for name,v in args.items(): src=src.replace('@'+name+'@',str(v))
    assert '@' not in src
    func=dev.build(src,'cuts')
    out=dev.alloc(4*(2+5*CAP))
    a0=(-sign*N)%d[0] or d[0]
    amax=min(s//2,limit) if limit else s//2
    initial_chunk=chunk
    trials=0
    b0=1
    width=s
    while a0<=amax:
        if monotonic()>stop: raise TimeoutError((B,s,k,a0))
        blocks=min(1+(amax-a0)//d[0],max(1,chunk//s),65535)
        dev.call('cuMemsetD32_v2',out,0,C.c_size_t(2))
        bmax=min(s,b0+width-1)
        dev.launch(func,((bmax-b0+256)//256,blocks,1),[U(a0),U(amax),U(b0),U(bmax),out])
        vals=(U*2)()
        dev.call('cuMemcpyDtoH_v2',vals,out,C.c_size_t(8))
        count,bad=vals
        if bad==1 and blocks>1:
            chunk=s*(blocks//2)
            continue
        if bad==1 and bmax>b0:
            width=(bmax-b0+1)//2
            continue
        assert not bad and count<=CAP,(B,a0,b0,bmax,count,bad,blocks)
        raw=(U*(5*count))()
        if count:
            dev.call('cuMemcpyDtoH_v2',raw,Q(out.value+8),C.c_size_t(20*count))
        for a,b,c,d4,e in struct.iter_unpack('=IIIII',raw):
            assert b0<=b<=bmax
            assert a0<=a<a0+blocks*d[0]
            yield a,b,c,d4,e
        b0=bmax+1
        if b0>s:
            b0=1
            width=s
            a0+=blocks*d[0]
            chunk=initial_chunk
        trials+=1
        if trials%80==0: sleep(.01)

def independent(B,s,k,es,sign,stop,words=None,amax=None,record=False):
    # Use scaled coordinates. Cross-multiply by the rational target
    # from scratch for the required divisibilities at each prefix.
    N=B*(B+1)
    num=prod(p**(z*sign) for p,z in es.items() if z*sign>0)
    den=prod(p**(-z*sign) for p,z in es.items() if z*sign<0)
    M=[num*N**j//gcd(num*N**j,den*N**(k-j-1)) for j in range(k)]
    counts=[0]*k
    hits=[]
    def go(j,A,C,i,h,path):
        counts[j]+=1
        if counts[j]%2048==1 and monotonic()>stop: raise TimeoutError((B,s,k,j))
        if record and j==5:
            hits.append(path)
            return
        if j==k-1:
            assert h==s and i<s
            if A*den==num*N**j and N*C+sign*(s-i)*A==N*A:
                raise ValueError(('possible return',B,s,k,sign,path+(s-i,)))
            return
        # C is the still other coordinate at the same denominator.
        alpha=sign*A
        target=-N*C
        g=gcd(abs(alpha),M[j+1])
        if target%g: return
        step=M[j+1]//g
        root=(target//g*pow(alpha//g,-1,step))%step or step
        headroom=s-i-(k-j-1)//2
        if not j:
            headroom=min(headroom,s//2)
            if amax:headroom=min(headroom,amax)
        for r in range(root,headroom+1,step):
            if j==k-2 and i+r!=s: continue
            u=alpha*r-target
            assert u%M[j+1]==0
            go(j+1,u,N*A,h,i+r,path+(r,))
    if words is None:
        go(0,1,1,0,0,())
    else:
        for path in words:
            i=h=0
            A=C=1
            for j,r in enumerate(path,1):
                assert 1<=r<=s-i-(k-j)//2 and (j!=1 or 2*r<=s)
                i,h=h,i+r
                A,C=N*C+sign*A*r,N*A
                assert A%M[j]==0
            go(5,A,C,i,h,path)
    return counts,sorted(hits)


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    chunk=int(os.getenv('BF_CHUNK','250000'))
    assert 1<=chunk<=4000000
    rows=list(map(json.loads,Path(__file__).with_name('meet-12-220-100000.jsonl').read_text().splitlines()))
    dev=Device()
    try:
        for B,k,sign,amax in [(7644,10,-1,4),(30855,10,1,30)]:
            _,s,lo,hi,z=next(w for w in rows if w[0]==B)
            es=dict(z)
            _,a=independent(B,s,k,es,sign,stop,amax=amax,record=True)
            b=sorted(five(dev,B,s,k,es,sign,stop,chunk,amax))
            assert a==b
            print('Control',B,k,amax,len(a),flush=True)
        for spec in os.environ['BF_FIVE_CUTS'].split(','):
            B,k,sign=map(int,spec.split('/'))
            _,s,lo,hi,z=next(w for w in rows if w[0]==B)
            es=dict(z)
            assert lo<=k<=hi and abs(sign)==1
            t=monotonic()
            counts,_=independent(B,s,k,es,sign,stop,words=five(dev,B,s,k,es,sign,stop,chunk))
            print('Completed depth five',B,s,k,sign,counts,round(monotonic()-t,3),flush=True)
        print('Completed five cuts',round(monotonic()-start,2),flush=True)
    finally:
        dev.close()
