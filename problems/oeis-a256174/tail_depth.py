"""Extra divisibility and suffix energy pruning for B=7644."""
import os,ctypes as C,struct
from fractions import Fraction as F
from math import prod
from time import monotonic
from depth import Device, U, Q, cuts, check, kernel, MAX

B=7644
s=5302
N=B*(B+1)
z={2:-11,3:5,5:-2,7:0,11:-6,13:0,139:4}
L=prod(F(p)**j for p,j in z.items())
b=N**3*(L-1/L)-2*s*N*N
emin=int(2*s**3-6*b)
emax=int(2*s**3-6*(1-F(s*s,N*N))*b)
assert 0<emin<emax<2*s**3

def valid(w):
    x=y=e=a=h=0
    for i,r in enumerate(w):
        if i%2:
            y+=r
        else:
            x+=r
        j=x-y
        e+=abs(j**3-h**3)
        a+=r*(j+h)
        h=j
    j=abs(h)
    u=a+j*h
    v=e+j**3
    l,r=s-x,s-y
    t=2*min(l,r)
    m=max(0,abs(u)-2*s)
    return 3*m*m<=4*t*(emax-v) and v<=emax and 2*v+3*(2*s*j-h*u+2*t*l*r)>=2*emin

def build(k,lanes):
    d=cuts(B,k,z,-1)[:6]
    q,rem=divmod(d[5],48400)
    assert not rem and N**2%q==0 and d[:2]==[1,1] and q in (405769,637)
    src=kernel(B,s,k,-1,d[:5]+[48400])
    # Preserve the full sixth modulus with the complementary factor q.
    # The final W_6 modulo q is the product of the first six signed factors.
    assert prod(d[:5])%7 and prod(d[:5])%13
    src=src.replace('extern "C"',f"""
__device__ __forceinline__ Z au(Z x){{return x<0?-x:x;}}
__device__ __forceinline__ Z cub(Z x){{return x*x*x;}}
__device__ __forceinline__ bool test(Z x,Z y,Z h,Z a,Z e){{
  Z j=au(h),u=a+j*h,v=e+cub(j);
  if (v>{emax}LL)return false;
  Z l={s}-x,r={s}-y,t=2*(l<r?l:r);
  Z m=au(u)-{2*s};
  if(m>0 && 3*m*m>4*t*({emax}LL-v))return false;
  return 2*v+3*({2*s}*j-h*u+2*t*l*r)>={2*emin}LL;
}}
extern "C" """)
    src=src.replace('bmin+threadIdx.x+blockIdx.x*blockDim.x',f'bmin+(threadIdx.x+blockIdx.x*blockDim.x)/{lanes}')
    src=src.replace('for(U r3=f3;',f'if(!f3)return; step3=step3; for(U r3=f3+(threadIdx.x%{lanes})*step3;').replace('r3+=step3','r3+='+str(lanes)+'*step3')
    src=src.replace('step3=step3; ','')
    src=src.replace('for(U r4=f4;', 'if(!f4)continue; for(U r4=f4+(blockIdx.z%split4)*step4;').replace('r4+=step4','r4+=split4*step4')
    src=src.replace('for(U r5=f5;', 'if(!f5)continue; for(U r5=f5+(blockIdx.z/split4)*step5;').replace('r5+=step5','r5+=(gridDim.z/split4)*step5')
    src=src.replace('U *o) {','U *o, U split4) {')
    for i in range(1,7):
        sgn='+' if i%2 else '-'
        j=i-1
        code=f"""
        Z x{i}=x{j}{'+'+'r'+str(i) if i%2 else ''};
        Z y{i}=y{j}{'+'+'r'+str(i) if i%2==0 else ''};
        Z h{i}=x{i}-y{i};
        Z area{i}=area{j}+(h{i}+h{j})*r{i};
        Z eng{i}=eng{j}+au(cub(h{i})-cub(h{j}));
        if(!test(x{i},y{i},h{i},area{i},eng{i})){'return' if i<3 else 'continue'};
        L q{i}=q{j}*r{i}%{q}ULL;
"""
        if i==1:
            code=code.replace(f'q0*r1',f'({N}ULL-r1)')
            code='Z x0=0,y0=0,h0=0,area0=0,eng0=0;\n'+code
        if i in (1,2):
            key='    L a1=' if i==1 else '    Z delta='
        else:
            key=f'        L val{i}=' if i<6 else '    U slot='
        if i==6:code+='        if(q6)continue;\n'
        assert src.count(key)==1
        src=src.replace(key,code+key)
    return src

def job(k,dev,stop,lanes,budget,first,last,upto):
    assert 1<=lanes<=256 and 256%lanes==0
    assert 1<=first<=last<=s//2 and 1<=upto<=s
    prog=build(k,lanes)
    func=dev.build(prog,'depth')
    buf=dev.alloc(4*(2+6*MAX))
    d=cuts(B,k,z,-1)[:6]
    def emit(a,num,l,r,level=0):
        if monotonic()>stop:raise TimeoutError((k,a,num,l,r))
        dev.call('cuMemsetD32_v2',buf,0,C.c_size_t(2))
        z4,z5=[(1,1),(8,1),(16,8),(64,32),(128,256)][level]
        dev.launch(func,(((r-l+1)*lanes+255)//256,num,z4*z5),[U(a),U(l),U(r),buf,U(z4)])
        pair=(U*2)()
        dev.call('cuMemcpyDtoH_v2',pair,buf,C.c_size_t(8))
        count,bad=pair
        if bad and num>1:
            h=num//2
            yield from emit(a,h,l,r,level)
            yield from emit(a+h,num-h,l,r,level)
            return
        if bad and r-l>=(256 if level==0 and bad==2 else 8 if level==1 and bad==2 else 1):
            h=(l+r)//2
            yield from emit(a,num,l,h,level)
            yield from emit(a,num,h+1,r,level)
            return
        if bad==2 and level<4:
            yield from emit(a,num,l,r,level+1)
            return
        assert not bad and count<=MAX,(k,a,num,l,r,count,bad,level)
        if count:
            mem=(U*(6*count))()
            dev.call('cuMemcpyDtoH_v2',mem,Q(buf.value+8),C.c_size_t(24*count))
            for w in struct.iter_unpack('=6I',mem):
                assert a<=w[0]<a+num and l<=w[1]<=r and valid(w)
                yield w
    # A small exhaustive prefix rectangle, with direct integer checks.
    limits=(1,5) if k==12 else (2,500)
    _,_,ctrl=check(B,s,k,z,-1,d,stop,control=limits)
    ctrl=[w for w in ctrl if all(valid(w[:j]) for j in range(1,7))]
    got=sorted(emit(1,limits[0],1,limits[1]))
    assert got==ctrl,(k,len(got),len(ctrl))
    print('Matched',k,limits,len(ctrl),emin,emax,flush=True)
    tm=monotonic()
    a=first
    cnt=[0]*k
    while a<=last:
        num=min(last+1-a,max(1,budget//upto))
        raw,counts,_=check(B,s,k,z,-1,d,stop,words=emit(a,num,1,upto))
        assert raw==counts[6]
        cnt=[u+v for u,v in zip(cnt,counts)]
        a+=num
        if a>last or (a-first)%100<num:print('Progress',k,a-1,cnt[6:],round(monotonic()-tm,3),flush=True)
    print('Completed tail',k,first,last,upto,cnt[6:],round(monotonic()-tm,3),flush=True)

def main():
    assert __debug__
    k=int(os.environ['BF_TAIL'])
    assert k in (11,12)
    stop=monotonic()+int(os.getenv('BF_SEC','150'))
    dev=Device()
    try:
        job(k,dev,stop,int(os.getenv('BF_LANES','64')),int(os.getenv('BF_CHUNK','50000')),
            int(os.getenv('BF_FROM','1')),int(os.getenv('BF_TO',str(s//2))),int(os.getenv('BF_UPTO',str(s))))
    finally:dev.close()
