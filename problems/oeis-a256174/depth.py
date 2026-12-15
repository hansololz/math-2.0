"""Extend the bounded-length check using variable-depth scaled cut equations.
The last digit can use a divisor of the full increment. All emitted prefixes
are retested with integer arithmetic, including the omitted final factor.
"""
from pathlib import Path
from math import gcd,prod,log10
from time import monotonic
import os,struct,ctypes as C
from band_cuda import Device,U,Q
from verify_meet import get_rows
from audit_sieve import factors
from sympy import divisors

MAX=700000

def cuts(b,k,z,sg):
    n=b*(b+1)
    f=factors(n)
    assert set(z)==set(f)
    D=[prod(p**max(0,sg*z[p]+(2*i+1-k)*e) for p,e in f.items()) for i in range(k)]
    assert D[0]==1
    return [u//v for u,v in zip(D[1:],D)]


def choose(b,s,k,z):
    def rank(sg):
        d=cuts(b,k,z,sg)
        count=[0.]
        for j,w in enumerate(d,1):count.append(count[-1]+log10(s/(((j+1)//2)*w)))
        return max(count),count.index(max(count)),d,count
    (m,j,d,a),sg=min((rank(sg),sg) for sg in (1,-1))
    if m<5.5:return sg,[]
    end=next((t for t in range(max(j+1,3),7) if a[t]<5.8),6)
    tmax=min((2**62-1)//prod(d[2:end-1]),2**31-1)
    v=max(q for q in divisors(d[end-1]) if q<=tmax)
    return sg,d[:end-1]+[int(v)]


CODE=r"""
typedef unsigned long long L;
typedef long long Z;
typedef unsigned U;
template<L m> __device__ __forceinline__ L times(L x,L b) {
    L z=0;
    while(b) {
        if(b&1){ z+=x; if(z>=m)z-=m; }
        x+=x; if(x>=m)x-=m;
        b>>=1;
    }
    return z;
}
template<U d,int sg> __device__ __forceinline__ U solve(L x,L y,U &step) {
    Z a=x%d,b=d,u=1,v=0;
    while(b) {
        Z q=a/b;
        Z rem=a-q*b,z=u-q*v;
        a=b;b=rem;u=v;v=z;
    }
    if(y%a)return 0;
    step=d/a;
    Z t=(y/a)%step;
    Z r=(-sg*t*u)%step;
    return (U)(r<=0?r+step:r);
}
extern "C" __global__ void depth(U amin,U bmin,U bmax,U *o) {
"""

def kernel(b,s,k,sg,d):
    n=b*(b+1)
    t=len(d)
    assert 3<=t<=6 and s<100000 and n<10**10 and n>s and sg in (1,-1)
    assert all(0<x<2**31 and n*n%x==0 for x in d)
    assert prod(d[2:])<2**62
    quot,rem=divmod(n*n//d[0],d[1])
    assert quot-(s*(n+s))//d[1]>0
    assert quot+(rem+s*(n+s))//d[1]<2**64 and rem+s*(n+s)<2**63
    op='+' if sg==1 else '-'
    x=CODE+f"""
    const U s={s};
    U r1=amin+blockIdx.y*{d[0]}U;
    U r2=bmin+threadIdx.x+blockIdx.x*blockDim.x;
    if(r2>bmax||r2>s-{(k-2)//2})return;
    L a1=({n}ULL{op}r1)/{d[0]}ULL;
    Z delta={rem}LL{op}(Z)a1*r2;
    if(delta%{d[1]}LL)return;
    L a2=delta<0?{quot}ULL-(L)(-delta)/{d[1]}ULL:{quot}ULL+(L)delta/{d[1]}ULL;
    U work=0;
"""
    for i in range(3,t+1):
        m=prod(d[i-1:])
        y=n*n//d[i-2]
        g=gcd(y,m)
        w=m//g
        c=y//g%w
        v=f"(a{i-2}%{w}ULL)"
        eq='0ULL' if c==0 else (f"(({c}ULL*{v})%{w}ULL)*{g}ULL" if c*(w-1)<2**64
                            else f"times<{w}ULL>({c}ULL,{v})*{g}ULL")
        minus=''.join(f'-r{j}' for j in range(i%2 or 2,i,2))
        x+=f"""
    L b{i}={eq};
    U step{i},f{i}=solve<{d[i-1]}U,{sg}>(a{i-1},b{i},step{i});
    const U top{i}=s{minus}-{(k-i)//2};
    for(U r{i}=f{i};r{i} && r{i}<=top{i};r{i}+=step{i}){{
        if(++work>3000000U){{atomicOr(o+1,2U);return;}}
"""
        if i<t:
            mul=(f"(a{i-1}%{m}ULL)*r{i}%{m}ULL" if (m-1)*s<2**64 else
                 f"times<{m}ULL>(a{i-1}%{m}ULL,r{i})")
            x+=f"""
        L val{i}={mul};
        L a{i}=((b{i}+{m}ULL{op}val{i})%{m}ULL)/{d[i-1]}ULL;
"""
    x+=f"""
    U slot=atomicAdd(o,1U);
    if(slot>={MAX}U){{atomicOr(o+1,1U);return;}}
"""
    for i in range(1,t+1):x+=f"    o[{i+1}+{t}*slot]=r{i};\n"
    return x+'}\n'*(t-1)


def generate(dev,buf,func,b,s,d,sg,limits,stop,budget):
    # Split both axes as required. The work guard is per thread;
    # a counter overflow with no work flag is caught by the output flag.
    n=b*(b+1)
    start=(-sg*n)%d[0] or d[0]
    amax,bmax=limits
    t=len(d)
    def emit(a,num,l,r):
        if monotonic()>stop:raise TimeoutError((b,a,num,l,r))
        dev.call('cuMemsetD32_v2',buf,0,C.c_size_t(2))
        dev.launch(func,((r-l+256)//256,num,1),[U(a),U(l),U(r),buf])
        pair=(U*2)()
        dev.call('cuMemcpyDtoH_v2',pair,buf,C.c_size_t(8))
        count,bad=pair
        if bad==1 and num>1:
            j=num//2
            yield from emit(a,j,l,r)
            yield from emit(a+j*d[0],num-j,l,r)
            return
        if bad==1 and l<r:
            j=(l+r)//2
            yield from emit(a,num,l,j)
            yield from emit(a,num,j+1,r)
            return
        assert bad==0 and count<=MAX,(b,a,num,l,r,count,bad)
        if count:
            mem=(U*(t*count))()
            dev.call('cuMemcpyDtoH_v2',mem,Q(buf.value+8),C.c_size_t(t*count*4))
            for w in struct.iter_unpack('='+t*'I',mem):
                assert a<=w[0]<a+d[0]*num and l<=w[1]<=r
                yield w
    while start<=amax:
        num=min(1+(amax-start)//d[0],max(1,budget//bmax),65535)
        yield from emit(start,num,1,bmax)
        start+=num*d[0]


def check(b,s,k,z,sg,d,stop,words=None,control=None):
    # Direct W_i and simultaneous gcd against the other end.
    N=b*(b+1)
    u=prod(p**(sg*j) for p,j in z.items() if sg*j>0)
    v=prod(p**(-sg*j) for p,j in z.items() if sg*j<0)
    D=[u*N**i//gcd(u*N**i,v*N**(k-i-1)) for i in range(k)]
    t=len(d)
    partial=prod(d)
    assert all(prod(d[:i])==D[i] for i in range(t)) and D[t]%partial==0
    counts=[0]*k
    raw=0
    hit=[]
    def search(i,x,y,l,r,w):
        counts[i]+=1
        if counts[i]%2048==1 and monotonic()>stop:raise TimeoutError((b,k,i))
        if control and i==t:
            hit.append(w)
            return
        if i==k-1:
            assert r==s and l<s
            if x*v==u*N**i and N*x==N*y+sg*(s-l)*x:
                raise ValueError(('return',b,k,w+(s-l,)))
            return
        top=s-l-(k-i-1)//2
        if not i:top=min(top,s//2)
        if control and i<2:top=min(top,control[i])
        mod=partial if control and i+1==t else D[i+1]
        g=gcd(mod,x)
        if N*y%g:return
        step=mod//g
        first=(-sg*(N*y//g)*pow(x//g,-1,step))%step or step
        for j in range(first,top+1,step):
            if i==k-2 and j+l!=s:continue
            search(i+1,N*y+sg*j*x,N*x,r,l+j,w+(j,))
    if words is None:
        search(0,1,1,0,0,())
    else:
        for w in words:
            raw+=1
            x=y=1
            l=r=0
            for i,j in enumerate(w,1):
                assert 1<=j<=s-l-(k-i)//2 and (i>1 or 2*j<=s)
                x,y=N*y+sg*j*x,N*x
                assert x%(partial if i==t else D[i])==0
                l,r=r,l+j
            if not x%D[t]:search(t,x,y,l,r,w)
    return raw,counts,hit


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','600'))
    budget=int(os.getenv('BF_CHUNK','1000000'))
    assert 1<=budget<=5000000
    folder=Path(__file__).parent
    rows=get_rows(folder/'hash-12-220-100000.jsonl',12,220,100000)
    assert rows==get_rows(folder/'meet-12-220-100000.jsonl',12,220,100000)
    mode=os.environ['BF_DEPTH']
    num=0
    todo=0
    dev=Device()
    try:
        buf=dev.alloc(4*(2+MAX*6))
        for b,s,lo,hi,Z in rows:
            z=dict(Z)
            for k in range(max(lo,11),hi+1):
                if os.getenv("BF_LENGTH") and k!=int(os.environ["BF_LENGTH"]):continue
                if str(b) in os.getenv("BF_SKIP","").split(","):continue
                if b<int(os.getenv("BF_FROM","0")):continue
                sg,d=choose(b,s,k,z)
                if b in (30855,22550):
                    # Energy lower bound including both endpoints.
                    n=b*(b+1)
                    u=prod(p**j for p,j in z.items() if j>0)
                    v=prod(p**(-j) for p,j in z.items() if j<0)
                    # (1-s^2/N^2) * B <= D3 <= s^3/3*(1-1/(k-1)^2)
                    energy_num=n**3*(u*u-v*v)-2*s*n*n*u*v
                    assert 3*(k-1)**2*(n*n-s*s)*energy_num > ((k-1)**2-1)*s**3*n*n*u*v
                    if mode in ('all','cpu'):
                        todo+=1;num+=1
                        print("Energy",b,s,k,flush=True)
                    continue
                if mode=='control' and not d:continue
                if mode=='cpu' and d or mode=='gpu' and not d:continue
                if mode not in ('cpu','gpu','all','control') and str(b)+'/'+str(k) not in mode.split(','):continue
                todo+=1
                tm=monotonic()
                print("Start",b,s,k,sg,d,flush=True)
                words=None
                if d:
                    func=dev.build(kernel(b,s,k,sg,d),'depth')
                    first=(-sg*b*(b+1))%d[0] or d[0]
                    limits=(min(s//2,first+(0 if k==12 else 2)*d[0]),min(s,5 if k==12 else 100))
                    _,_,ctrl=check(b,s,k,z,sg,d,stop,control=limits)
                    got=list(generate(dev,buf,func,b,s,d,sg,limits,stop,budget))
                    assert sorted(got)==ctrl,(b,s,k,len(got),len(ctrl))
                    print('Control',b,s,k,len(ctrl),flush=True)
                    if mode=='control':continue
                    words=generate(dev,buf,func,b,s,d,sg,(s//2,s),stop,budget)
                raw,cnt,_=check(b,s,k,z,sg,d,stop,words=words)
                print('Closed',b,s,k,sg,raw,cnt,round(monotonic()-tm,2),flush=True)
                num+=1
        assert todo and (mode=='control' or num==todo)
        print('Completed depth',mode,todo,num,round(monotonic()-start,2),flush=True)
    finally:dev.close()
