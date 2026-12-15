"""Independent full-width arithmetic for bounded prefix checks.
Store the exact scaled coordinate in five 32-bit limbs, including during
multiplication and before division. All intermediate bounds checked on host.
"""
import os,ctypes as C
from time import monotonic
from fractions import Fraction
from math import gcd,prod
from pathlib import Path
from verify_meet import get_rows
from band_cuda import Device,U
from reschedule import Table
from depth import cuts,check
from channels import processor,energy

CODE=r"""
using U=unsigned;
using T=unsigned long long;
using Z=long long;
struct Whole { U a[5]; };
#define FN __device__ __forceinline__

FN Whole init(T x){ return Whole{{U(x),U(x>>32),0,0,0}}; }
FN Whole mul(Whole x,T y){
    Whole u=init(0);
    #pragma unroll
    for(U j=0;j<2;j++){
        U v=U(y>>(32*j));
        T carry=0;
        #pragma unroll
        for(U i=0;i<5-j;i++){
            T t=T(x.a[i])*v+u.a[i+j]+carry;
            u.a[i+j]=U(t);
            carry=t>>32;
        }
    }
    return u;
}
template<bool pos> FN Whole combine(Whole u,Whole v){
    T carry=pos?0:1;
    #pragma unroll
    for(U i=0;i<5;i++){
        T n=T(u.a[i])+(pos?v.a[i]:~v.a[i])+carry;
        u.a[i]=U(n);
        carry=n>>32;
    }
    return u;
}
template<U m> FN Whole quotient(Whole x,U *fail){
    T carry=0;
    #pragma unroll
    for(int i=4;i>=0;i--){
        T n=(carry<<32)|x.a[i];
        x.a[i]=n/m;
        carry=n%m;
    }
    if(carry)atomicOr(fail,4U);
    return x;
}
template<T m> FN T residue(Whole x){
    T out=0;
    #pragma unroll
    for(int i=4;i>=0;i--){
        if(m<4294967296ULL)
            out=((out<<32)|x.a[i])%m;
        else{
            out=((out<<16)|(x.a[i]>>16))%m;
            out=((out<<16)|(x.a[i]&65535U))%m;
        }
    }
    return out;
}
// Return first positive length or 0 if unsolvable. The input y is the constant,
// with solution x*r == -sign*y mod m. All signs use unsigned residues.
template<T m,bool pos> FN T roots(Whole x,Whole y,T &period){
    Z a=residue<m>(x),b=m,u=1,v=0;
    while(b){
        Z q=a/b,z=a-b*q,t=u-v*q;
        a=b;b=z;u=v;v=t;
    }
    T f=residue<m>(y);
    if(f%a)return 0;
    period=m/a;
    T w=f/a,h=u<0?-u:u,r=0;
    if((u>0)==pos && h)h=period-h;
    if(m<=4294967296ULL)r=w*h%period;
    else while(w){
        if(w&1U)r=(r+h)%period;
        h=(2*h)%period;
        w>>=1;
    }
    return r?r:period;
}
FN Z absz(Z x){return x>=0?x:-x;}
FN Z cube(Z x){return x*x*x;}
FN bool gt(T a,T b,T c,T d){
    // Compare exact products including the high 64 bits.
    T ab=a*b,cd=c*d;
    T ah=__umul64hi(a,b),ch=__umul64hi(c,d);
    return ah>ch||(ah==ch&&ab>cd);
}
"""


def kernel(b,s,k,z,sg,t,lanes,gate):
    n=b*(b+1)
    d=cuts(b,k,z,sg)[:t]
    assert 3<=t<k-1 and sg in (-1,1) and n>2*s and 0<s<100000 and n<2**38
    assert 1<=lanes<=256 and 256%lanes==0
    assert all(0<m<2**32 for m in d[:-1]) and 0<d[-1]<2**47
    assert all(n*n%m==0 for m in d)
    assert all((n+s)**j<2**160*prod(d[:j-1]) for j in range(1,t+1))
    assert all(n*n//m<2**64 for m in d[1:-1])
    u=prod(Fraction(p)**j for p,j in z.items())
    low,high=energy(n,s,u)
    assert 64*s**3<2**63 and low>=0 and high<2*s**3
    pos='true' if sg>0 else 'false'
    op='+' if sg>0 else '-'
    w,r=divmod(n*n//d[0],d[1])
    assert w>(s*(n+s))//d[1] and w+(r+s*(n+s))//d[1]<2**64 and r+s*(n+s)<2**63
    src=CODE+f"""
extern "C" __global__ void table(U first,U left,U right,U *out,U *fail,U t3,U t4,U t5,U guard,U *keys,U count){{
    const Z s={s};
    U col=(blockIdx.x*blockDim.x+threadIdx.x)/{lanes}U;
    if(col>=count)return;
    U index=blockIdx.y*count+col;
    T r1=first?first+blockIdx.y*{d[0]}U:keys[2*col];
    T r2=first?left+col:keys[2*col+1];
    if(r2>s-{(k-2)//2})return;
    U shift=threadIdx.x%{lanes}+{lanes}*(blockIdx.z%t3);
    U jump={lanes}*t3;
    U layer=blockIdx.z/t3,work=0;
    T v1=({n}ULL{op}r1)/{d[0]}ULL;
    Z correction={r}LL{op}(Z)v1*(Z)r2;
    if(correction%{d[1]}LL)return;
    Whole i1=init(v1);
    Whole i2=init(correction<0?{w}ULL-(T)(-correction)/{d[1]}ULL:{w}ULL+(T)correction/{d[1]}ULL);
"""
    if gate:src+='    Z h0=0,a0=0,e0=0,x0=0,y0=0;\n'
    for j in range(1,t+1):
        i=j-1
        if j>=3:
            m=d[i]
            start={3:'shift',4:'layer%t4',5:'layer/t4'}.get(j,'0')
            stride={3:'jump',4:'t4',5:'t5'}.get(j,'1')
            prev='+'.join('r'+str(h) for h in range(j%2 or 2,j,2))
            src+=f"""
    Whole b{j}=mul(i{j-2},{n*n//d[i-1]}ULL);
    T step{j}=1,base{j}=roots<{m}ULL,{pos}>(i{i},b{j},step{j});
    if(!base{j}){'return' if j==3 else 'continue'};
    T top{j}=s-({prev})-{(k-j)//2};
    for(T r{j}=base{j}+step{j}*({start});r{j}<=top{j};r{j}+=step{j}*({stride})){{
        if(++work>guard){{atomicOr(fail+1+index,1U);atomicOr(fail,2U);return;}}
"""
        if gate:
            abort='return' if j<=2 else 'break'
            src+=f"""
        Z x{j}=x{i}{'+r'+str(j) if j%2 else ''},y{j}=y{i}{'+r'+str(j) if not j%2 else ''};
        Z h{j}=x{j}-y{j};
        Z e{j}=e{i}+absz(cube(h{j})-cube(h{i}));
        Z a{j}=a{i}+(h{i}+h{j})*(Z)r{j};
        {{
            Z h=h{j},a=a{j}+h*absz(h),e=e{j}+cube(absz(h));
            Z u=s-x{j},v=s-y{j},m=2*(u<v?u:v),f=absz(a)-2*s;
            if(e>{high}LL||(f>0&&gt(3*f,f,4*m,{high}LL-e))){abort};
            if(2*(e-{low}LL)+3*(2*s*absz(h)-h*a+2*m*u*v)<0){abort};
"""
            if gate>=2:
                # Grouping the remaining colors in either order bounds A.
                src+=f"            if(a{j}+h*h-2*u*u>2*s||a{j}+2*v*v-h*h< -2*s){abort};\n"
            src+='        }\n'
        if 3<=j<t:
            src+=f'        Whole i{j}=quotient<{d[i]}U>(combine<{pos}>(b{j},mul(i{i},r{j})),fail);\n'
    src+="""
        U slot=atomicAdd(out,1U);
        if(slot>=1000000U){atomicOr(fail,1U);return;}
"""
    for j in range(1,t+1):src+=f'        out[{t}*slot+{j}]=r{j};\n'
    return src+'}\n'*(t-1),d

class FullTable(Table):
    def __init__(self,dev,code,lanes,step,t):
        self.dev=dev
        self.fn=dev.build(code,'table')
        self.lanes=lanes
        self.step=step
        self.depth=t
        self.buf=dev.alloc(4*(1+self.MAX*t))
        self.flags=dev.alloc(4*2000001)
        self.keys=dev.alloc(4*4000000)
        self.levels=[(1,1,1,6144),(2,4,2,10000),(8,16,4,20000),
                     (16,32,16,90000),(16,64,32,600000)]
        self.retries=[0]*len(self.levels)


def main():
    assert __debug__
    stop=monotonic()+int(os.getenv('BF_SEC','300'))
    b=int(os.environ['BF_WHOLE'])
    k=int(os.getenv('BF_LENGTH','12'))
    rows=get_rows(Path(__file__).parent/'meet-12-220-100000.jsonl',12,220,100000)
    [(_,s,lo,hi,pairs)]=[row for row in rows if row[0]==b and row[2]<=k<=row[3]]
    z=dict(pairs)
    sg,t,gate,lanes={25640:(-1,7,2,8),44289:(1,6,2,32),66065:(-1,6,0,2),
                     7644:(-1,7,1,128),22814:(1,6,0,1),6440:(-1,5,0,2)}[b]
    t=int(os.getenv('BF_DEPTH_TO',str(t)))
    gate=int(os.getenv('BF_GATE',str(gate)))
    lanes=int(os.getenv('BF_LANES',str(lanes)))
    first=int(os.getenv('BF_FROM','1'))
    last=int(os.getenv('BF_TO',str(s//2)))
    budget=int(os.getenv('BF_CHUNK','180000'))
    upto=int(os.getenv('BF_UPTO',str(s)))
    assert 1<=first<=last<=s//2 and 1<=upto<=s and 1<=budget<=2000000
    prog,d=kernel(b,s,k,z,sg,t,lanes,gate)
    step=d[0]
    origin=(-sg*b*(b+1))%step or step
    if os.getenv('BF_INDEXED'):
        from whole_cache import Indexed
        assert (b,s,k,sg,t)==(7644,5302,12,-1,7)
        assert all((b*(b+1)+s)**j<2**128*prod(d[:j-1]) for j in range(1,t+1))
        dev=Indexed()
    else:
        dev=Device()
    try:
        table=FullTable(dev,prog,lanes,step,t)
        rect=(1,5) if b==7644 else (origin+step*2,100)
        _,ctrl=processor(b,s,k,z,sg,t,stop,rect=rect,strength=gate)
        test=sorted(table.emit(origin,(rect[0]-origin)//step+1,1,rect[1],stop))
        assert test==ctrl,(b,k,len(test),len(ctrl))
        print('Control',b,s,k,t,gate,lanes,rect,len(ctrl),flush=True)
        prev=start=monotonic()
        a=first+(origin-first)%step
        counts=[0]*k
        while a<=last:
            num=min(65535,(last-a)//step+1,max(1,budget//upto))
            stream=table.emit(a,num,1,upto,stop)
            raw,here,_=check(b,s,k,z,sg,d,stop,words=stream)
            assert raw==here[t]
            counts=[x+y for x,y in zip(counts,here)]
            a+=step*num
            if monotonic()-prev>25:
                prev=monotonic()
                print('Progress',b,k,a-step,counts[t:],table.retries,round(prev-start,2),flush=True)
        print('Completed whole',b,s,k,t,first,last,upto,counts[t:],table.retries,round(monotonic()-start,3),flush=True)
    finally:dev.close()
