"""Verify bounded lengths using separate prime-power residues for the raw
continuants. Combine arithmetic progressions by lifting one factor at a time.
"""
import ctypes as C
from fractions import Fraction as F
from math import gcd,prod
from pathlib import Path
from time import monotonic
import os,struct
from band_cuda import Device,Q,U
from audit_sieve import factors
from verify_meet import get_rows
from cuts import validate,search

MAX=1100000

def energy(n,s,L):
    value=n**3*(L-1/L)-2*s*n*n
    a=int(2*s**3-6*value)
    b=int(2*s**3-6*(1-F(s*s,n*n))*value)
    return a,b

PRE=r"""
using T = unsigned long long;
using J = long long;
using I = unsigned int;
template<T m> __device__ __forceinline__ T mul(T a,T b){
    T out=0;
    for(;a;a>>=1){
       if(a&1)out=(out+b)%m;
       b=(2*b)%m;
    }
    return out;
}
// Cut x*r+y=0 mod m on the progression r=c+d*j.
template<T m> __device__ __forceinline__ bool intersect(T &c,T &d,T x,T y){
    J a=(x*d)%m,b=m;
    J alpha=1,beta=0;
    while(b>0){
        J q=a/b;
        J t=alpha-q*beta;
        a=a-q*b;
        J t0=a;a=b;b=t0;
        alpha=beta;beta=t;
    }
    T w=(x*c+y)%m;
    if(w%a)return false;
    J div=m/a;
    J hop=(-(J)(w/a)*alpha)%div;
    c+=d*(hop<0?hop+div:hop);
    d*=div;
    return true;
}
__device__ __forceinline__ J mag(J x){return x<0?-x:x;}
"""

def feasible(w,s,low,high,strength=1):
    x=y=P=G=d=0
    for j,r in enumerate(w):
        if j%2==0:
            d+=P*r; G+=y*r; x+=r
        else:
            d+=G*r; P+=x*r; y+=r
        h=x-y
        l=s-x
        v=s-y
        t=2*min(l,v)
        A=x*x-y*y+2*(P-G)+h*abs(h)
        E=x**3+y**3-3*x*y*(x+y)+6*(x*P+y*G-d)+abs(h)**3
        if E>high or 3*max(0,abs(A)-2*s)**2>4*t*(high-E):return False
        if 2*(low-E)>3*(2*s*abs(h)-h*A+2*t*l*v):return False
        if strength>=2 and 2*max(P+x*v,G+y*l)>s*s+s:return False
    return True

def kernel(b,s,k,z,sign,depth,lanes,strength):
    n=b*(b+1)
    f=factors(n)
    L=prod(F(p)**j for p,j in z.items())
    low,high=energy(n,s,L)
    assert 3<=depth<k-1 and sign in (-1,1)
    assert 1<=lanes<=256 and not 256%lanes and n>s and s<100000
    assert set(f)==set(z)
    mod={p:[p**max(0,sign*z[p]+(2*i+1-k)*e) for i in range(depth+1)] for p,e in f.items()}
    mod={p:m for p,m in mod.items() if m[-1]>1}
    assert all(a[0]==1 and a[-1]<2**60 for a in mod.values())
    step=prod(m[1] for m in mod.values())
    assert 1<=step<=s
    wide=16*s**4>=2**63
    if strength:
        assert 64*s**3<2**63 and 0<=low<=high<2*s**3
    body=PRE+f"""
extern "C" __global__ void scan(I first,I left,I right,I *out,I *fail,I t4,I t5,I guard){{
    const J s={s};
    I r1=first+blockIdx.y*{step}U;
    I r2=left+(blockDim.x*blockIdx.x+threadIdx.x)/{lanes};
    if(r2>right||r2>s-{(k-2)//2})return;
    I work=0;
"""
    if strength:body+='    J x0=0,y0=0,P0=0,G0=0,D0=0;\n'
    if strength and wide:
        body=body.replace('extern "C"',r"""
__device__ __forceinline__ bool gtprod(T a,T b,T c,T d){
    T u=__umul64hi(a,b),v=__umul64hi(c,d);
    return u==v?a*b>c*d:u>v;
}
extern "C" """)
    for j in range(1,depth+1):
        i=j-1
        inc=1
        op='+' if sign>0 else '-'
        if j>=3:
            body+=f"""    T c{j}=0,d{j}=1;bool ok{j}=true;\n"""
        for p,m in mod.items():
            M=m[-1]
            u=m[j]//m[i]
            C0=n*n%M
            a=f'w{j-2}_{p}'
            if j==1:term=f'{n%M}ULL'
            elif j==2:term=f'{C0}ULL'
            elif not C0:term='0ULL'
            elif C0*(M-1)<2**64:term=f'({C0}ULL*{a})%{M}ULL'
            else:term=f'mul<{M}ULL>({C0}ULL,{a})'
            body+=f'    T b{j}_{p}={term};\n'
            if j>=3 and u>1:
                inc*=u
                assert u<2**31 and inc<2**61 and u*inc+u<2**64
                xx=f'(w{i}_{p}%{m[j]}ULL)/{m[i]}ULL'
                if sign<0:xx=f'({u}ULL-{xx})'
                yy=f'(b{j}_{p}%{m[j]}ULL)/{m[i]}ULL'
                body+=f'    ok{j}=ok{j}&&intersect<{u}ULL>(c{j},d{j},{xx},{yy});\n'
        if j>=3:
            offset={3:f'(threadIdx.x%{lanes})',4:'(blockIdx.z%t4)',5:'(blockIdx.z/t4)'}.get(j,'0')
            stride={3:str(lanes),4:'t4',5:'t5'}.get(j,'1')
            assert inc*65536+s<2**64
            used='+'.join(f'r{i}' for i in range(1 if j%2 else 2,j,2))
            body+=f"""
    if(!ok{j}){'return' if j==3 else 'continue'};
    T top{j}=s-({used})-{(k-j)//2};
    for(T r{j}=(c{j}?c{j}:d{j})+d{j}*{offset};r{j}<=top{j};r{j}+=d{j}*{stride}){{
      if(++work>guard){{atomicOr(fail+1+blockIdx.y*(right-left+1)+r2-left,1U);atomicOr(fail,2U);return;}}
"""
        for p,m in mod.items():
            M=m[-1]
            a=f'w{i}_{p}' if i else '1ULL'
            term=f'({a}*r{j})%{M}ULL' if (M-1)*s<2**64 else f'mul<{M}ULL>(r{j},{a})'
            body+=f'    T w{j}_{p}=(b{j}_{p}+{M}ULL{op}{term})%{M}ULL;\n'
            if m[j]>1:
                if j<3:body+=f'    if(w{j}_{p}%{m[j]}ULL)return;\n'
                else:body+=f'    if(w{j}_{p}%{m[j]}ULL){{atomicOr(fail,4U);return;}}\n'
        if strength:
            quit='return' if j<3 else ('break' if os.getenv('BF_BREAK')=='1' else 'continue')
            over=f'gtprod(3*w,w,4*m,{high}LL-e)' if wide else f'3*w*w>4*m*({high}LL-e)'
            if j%2:
                body+=f"""    J x{j}=x{i}+r{j},y{j}=y{i},P{j}=P{i},G{j}=G{i}+y{i}*r{j},D{j}=D{i}+P{i}*r{j};\n"""
            else:
                body+=f"""    J x{j}=x{i},y{j}=y{i}+r{j},P{j}=P{i}+x{i}*r{j},G{j}=G{i},D{j}=D{i}+G{i}*r{j};\n"""
            body+=f"""
    {{
        J x=x{j},y=y{j},p=P{j},g=G{j},h=x-y,t=mag(h),a=x*x-y*y+2*(p-g)+h*t;
        J e=x*x*x+y*y*y-3*x*y*(x+y)+6*(x*p+y*g-D{j})+t*t*t;
        J u=s-x,v=s-y,m=2*(u<v?u:v),w=mag(a)-2*s;
        if(e>{high}LL||(w>0 && {over})) {quit};
        if(2*({low}LL-e)>3*(2*s*t-h*a+2*m*u*v)) {quit};
"""
            if strength>=2:body+=f"        if(2*(p+x*v)>s*s+s||2*(g+y*u)>s*s+s){quit};\n"
            body+="    }\n"
    body+=f"""    I ix=atomicAdd(out,1U);
    if(ix>={MAX}U){{atomicOr(fail,1U);return;}}
"""
    for j in range(1,depth+1):body+=f'    out[{depth}*ix+{j}]=r{j};\n'
    body+='}\n'*(depth-1)
    return body,step

def choice(b,s,k):
    # direction, GPU depth, lane count for digit three, energy filter
    heavy={
      (11,7644):(-1,6,32,1), (11,44289):(1,5,1,0), (11,66065):(-1,3,1,0),
      (12,5796):(1 if s==3680 else -1,5,1,0),
      (12,6440):(-1,5,1,0), (12,7644):(-1,7,256,2),
      (12,15180):(1,4,1,0), (12,22814):(1,6,1,0),
      (12,25640):(-1,7,1,2), (12,44289):(1,6,4,0), (12,66065):(-1,4,1,0)}
    neg={260,350,3444,3477,8924,9009,9470,17654}
    if k==11:neg.update([6440,25640])
    if k==12:neg.update([455,1869,2573,3705,11304,18920,20460,38664,41040])
    return heavy.get((k,b),(-1 if b in neg or b==5796 and s==5209 else 1,0,1,0))

def processor(b,s,k,z,sign,dep,stop,stream=None,rect=None,strength=0):
    n=b*(b+1)
    f=factors(n)
    div=[prod(p**max(0,sign*z[p]+(2*i+1-k)*e) for p,e in f.items()) for i in range(k)]
    goal=prod(F(p)**(sign*j) for p,j in z.items())
    low,high=energy(n,s,goal**sign)
    assert div[0]==1 and goal*n**(k-1)==div[-1]
    counts=[0]*k
    got=[]
    def go(w,x,y,u,v):
        j=len(w)
        counts[j]+=1
        if counts[j]%4096==1 and monotonic()>stop:raise TimeoutError((b,k,j))
        if rect and j==dep:
            if not strength or feasible(w,s,low,high,strength):got.append(w)
            return
        if j==k-1:
            assert v==0 and u>0
            if x==div[-1] and n*y+sign*u*x==n*x:raise ValueError(('return',b,s,w,u))
            return
        a=sign*x
        m=div[j+1]
        g=gcd(a,m)
        rhs=-n*y
        if rhs%g:return
        period=m//g
        start=((rhs//g)*pow(a//g,-1,period))%period or period
        top=u-(k-j-1)//2
        if j==0:top=min(top,s//2)
        if rect and j<2:top=min(top,rect[j])
        for r in range(start,top+1,period):
            if j==k-2 and r!=u:continue
            go(w+(r,),a*r-rhs,n*x,v,u-r)
    if stream is None:
        assert rect is not None
        go((),1,1,s,s)
    else:
        for w in stream:
            assert len(w)==dep and 2*w[0]<=s
            u=v=s
            x=y=1
            for i,r in enumerate(w,1):
                assert 1<=r<=u-(k-i)//2
                u,v=v,u-r
                x,y=sign*r*x+n*y,n*x
                assert x%div[i]==0
            if strength:assert feasible(w,s,low,high,strength)
            go(w,x,y,u,v)
    return counts,got


def scan(dev,buf,flag,b,s,k,z,opt,stop,budget,start,finish,control_only):
    sign,dep,lanes,strength=opt
    code,step=kernel(b,s,k,z,*opt)
    fn=dev.build(code,'scan')
    origin=(-sign*b*(b+1))%step or step
    levels=[(1,1,110000),(8,2,350000),(32,16,800000),(128,128,2000000)]
    retry=[0]*len(levels)
    def emit(a,num,lo,hi,level=0):
        if monotonic()>stop:raise TimeoutError((b,s,k,a,num,lo,hi,level))
        pairs=num*(hi-lo+1)
        assert 0<pairs<=5000000
        c4,c5,guard=levels[level]
        dev.call('cuMemsetD32_v2',buf,0,C.c_size_t(1))
        dev.call('cuMemsetD32_v2',flag,0,C.c_size_t(pairs+1))
        dev.launch(fn,(((hi-lo+1)*lanes+255)//256,num,c4*c5),
                   [U(a),U(lo),U(hi),buf,flag,U(c4),U(c5),U(guard)])
        size,bad=U(),U()
        dev.call('cuMemcpyDtoH_v2',C.byref(size),buf,C.c_size_t(4))
        dev.call('cuMemcpyDtoH_v2',C.byref(bad),flag,C.c_size_t(4))
        count,err=size.value,bad.value
        assert err<4,(b,k,a,num,lo,hi,err)
        if err&1:
            if num>1:
                n=num//2
                yield from emit(a,n,lo,hi,level)
                yield from emit(a+step*n,num-n,lo,hi,level)
                return
            if lo<hi:
                m=(lo+hi)//2
                yield from emit(a,num,lo,m,level)
                yield from emit(a,num,m+1,hi,level)
                return
            raise ArithmeticError(('output',b,k,a,lo,count))
        assert count<=MAX
        redo=set()
        if err&2:
            flags=(U*pairs)()
            dev.call('cuMemcpyDtoH_v2',flags,Q(flag.value+4),C.c_size_t(pairs*4))
            for off,v in enumerate(flags):
                if v:
                    x,y=divmod(off,hi-lo+1)
                    redo.add((a+x*step,lo+y))
            assert redo and level+1<len(levels),(b,k,a,num,lo,hi,len(redo),level)
        if count:
            arr=(U*(dep*count))()
            dev.call('cuMemcpyDtoH_v2',arr,Q(buf.value+4),C.c_size_t(dep*count*4))
            for w in struct.iter_unpack('='+dep*'I',arr):
                assert a<=w[0]<a+step*num and (w[0]-a)%step==0 and lo<=w[1]<=hi
                if w[:2] not in redo:yield w
        for x,y in sorted(redo):
            retry[level+1]+=1
            yield from emit(x,1,y,y,level+1)
    lim=(2,500) if (b,k)==(7644,11) else ((1,5) if b==7644 else (origin+2*step,100))
    _,control=processor(b,s,k,z,sign,dep,stop,rect=lim,strength=strength)
    gpu=sorted(emit(origin,1+(lim[0]-origin)//step,1,lim[1]))
    assert gpu==control,(b,k,len(control),len(gpu))
    print('Control',b,s,k,lim,len(control),flush=True)
    if control_only:return
    assert 1<=start<=finish<=s//2
    a=start+(origin-start)%step
    counts=[0]*k
    tm=monotonic()
    last=tm
    while a<=finish:
        num=min((finish-a)//step+1,max(1,budget//s),65535)
        out=emit(a,num,1,s)
        here,_=processor(b,s,k,z,sign,dep,stop,stream=out,strength=strength)
        counts=[x+y for x,y in zip(counts,here)]
        a+=step*num
        if monotonic()-last>30:
            last=monotonic()
            print('Progress',b,k,a-step,counts[dep:],retry,round(last-tm,2),flush=True)
    print('Checked',b,s,k,start,finish,step,dep,counts[dep:],retry,round(monotonic()-tm,2),flush=True)


def main():
    assert __debug__
    tm=monotonic()
    stop=tm+int(os.getenv('BF_SEC','480'))
    budget=int(os.getenv('BF_CHUNK','200000'))
    assert 1<=budget<=5000000
    base=Path(__file__).parent
    rows=get_rows(base/'meet-12-220-100000.jsonl',12,220,100000)
    assert rows==get_rows(base/'hash-12-220-100000.jsonl',12,220,100000)
    dev=None
    mode=os.environ['BF_CHANNELS']
    completed=0
    try:
        for row in rows:
            b,s,lo,hi,Z=row
            f,z,L=validate(row)
            for k in range(max(11,lo),hi+1):
                if os.getenv('BF_LENGTH') and k!=int(os.environ['BF_LENGTH']):continue
                if str(b) in os.getenv('BF_SKIP','').split(','):continue
                opt=choice(b,s,k)
                sg,dep,lanes,geo=opt
                if (mode=='cpu' and dep) or (mode in ('gpu','control') and not dep):continue
                if mode not in ('all','cpu','gpu','control') and f'{b}/{k}' not in mode.split(','):continue
                if b in (30855,22550):
                    _,cap=energy(b*(b+1),s,L)
                    assert cap*(k-1)**2<2*s**3
                    print('Energy',b,s,k,cap,flush=True)
                elif dep:
                    if dev is None:
                        dev=Device()
                        buf=dev.alloc(4*(1+MAX*8))
                        flag=dev.alloc(4*5000001)
                    assert dep<=8
                    print('Testing',b,s,k,opt,flush=True)
                    scan(dev,buf,flag,b,s,k,z,opt,stop,budget,int(os.getenv('BF_FROM','1')),
                        int(os.getenv('BF_TO',str(s//2))),mode=='control')
                else:
                    done,cnt=search(b,s,f,z,L,k,sg,100000000,stop)
                    assert done,(b,s,k,cnt)
                    print('Direct',b,s,k,sg,cnt,flush=True)
                completed+=1
        assert completed
        print('Completed channels',mode,completed,round(monotonic()-tm,2),flush=True)
    finally:
        if dev:dev.close()
