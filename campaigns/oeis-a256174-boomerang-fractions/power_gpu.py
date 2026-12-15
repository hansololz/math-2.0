"""Independent large-cofactor check using projected pairs and the quadratic in
the missing run. All polynomial evaluations on the GPU are modular. Any
survivors are tested with Python integers. See power-large.md.
"""
from array import array
import ctypes as C
from hashlib import sha256
import json
from math import isqrt
from os import getenv
from pathlib import Path
from time import monotonic, sleep

from band_cuda import Device, U, Q

CAPACITY = 3000000
MAX_OUT = 100000
MODS = (11*13*17, 19*23*29, 31*37, 41*43, 47*53, 59*61, 67*71,
        73*79, 83*89, 97*101, 103*107, 109*113, 127*131, 137*139,
        149*151, 157*163, 167*173, 179*181, 191*193, 197*199, 211*223)

CODE = r"""
typedef long long I;
typedef unsigned long long L;
typedef unsigned U;
struct Job { U m,p,J,i,j,u,first,last; };
struct Seed { U p,i,j,a,b,T,k; };
__device__ void put(U *counts,Seed *dest, Job w,U p,U k,U v,U cut,U cap){
    L D=(L)w.J*k;
    if (D*w.m<=cut || w.m%p==0) return;
    U r=atomicAdd(counts,1U);
    if (w.J==1) atomicAdd(counts+1,1U);
    if (r<cap) dest[r]={p,w.i,w.j,w.u*w.J,v,w.m*w.J,k};
}
extern "C" __global__ void enumerate(Job *jobs,U *div,U *counts,Seed *dest,U cut,U cap) {
    Job w=jobs[blockIdx.x];
    int m=w.m;
    I h=(int)w.u+(w.i==0 ? -m : w.i==3 ? m : 0);
    I shift=(w.j==0 ? -m : w.j==3 ? m : 0)*(I)w.J;
    I extra=(w.i+1==w.j || w.j+1==w.i) ? m*m : 0;
    if(h%w.J) {atomicAdd(counts+2,1U); return;}
    I alpha=h/w.J;
    for(U v=w.first+threadIdx.x; v<=w.last; v+=256){
        if(w.J>1 && v%w.p==0) continue;
        I z=alpha*((I)v+shift)+extra;
        if(z==0 || z>3*m*m || z< -3*m*m){atomicAdd(counts+2,1U); continue;}
        U n=z>0 ? z : -z;
        if(w.J>1){
            U k=1;
            while(n%w.p==0){
                k*=w.p; n/=w.p;
                put(counts,dest,w,w.p,k,v,cut,cap);
            }
        } else {
            while(n>1 && (L)n*w.m>(L)cut){
                U p=div[n],k=1;
                if(p<2 || n%p){atomicAdd(counts+2,1U); break;}
                do {
                    k*=p; n/=p;
                    put(counts,dest,w,p,k,v,cut,cap);
                } while(n%p==0);
            }
        }
    }
}

// Homogeneous discriminants of the quadratic after filling the second
// missing position by balance. Each factor is reduced before multiplying.
template<I M> __device__ __forceinline__ I residue(int pos,I a,I b,I n){
    I r,t,z;
    switch(pos){
    case 1: // 0,1
        r=b;
        t=a*a-a*b-2*a*n+b*n;
        z=a*a*b-a*b*b+2*a*b*n+b*b*n-4*b*n*n+4*n*n*n;
        break;
    case 2: // 0,2
        r=b;
        t=a*a+a*b-b*n;
        z=a*a*b+a*b*b+4*a*n*n-b*b*n-4*n*n*n;
        break;
    case 3: // 0,3
        r=a-b-2*n;
        t=a*b+a*n-b*n-2*n*n;
        z=a*a*b+a*a*n-a*b*b+b*b*n;
        break;
    case 6: // 1,2
        r=a*b;
        t=a-b-2*n;
        z=a*a*b-a*b*b-2*a*b*n-4*n*n*n;
        break;
    case 7: // 1,3
        r=a;
        t=a*b+a*n+b*b;
        z=a*a*b+a*a*n+a*b*b+4*b*n*n+4*n*n*n;
        break;
    default: // 2,3
        r=a;
        t=a*b+a*n-b*b-2*b*n;
        z=a*a*b+a*a*n-a*b*b+2*a*b*n+4*a*n*n+4*n*n*n;
    }
    return (((r%M)*(t%M)%M)*(z%M)%M+M)%M;
}
template<I M>
__device__ __forceinline__ bool pass(const unsigned char *qr, int pos, Seed w, I g){
    I t=w.T%M;
    I n=t*(1+(t*(w.k%M)%M)*(g%M))%M;
    return qr[residue<M>(pos,w.a%M,w.b%M,n)];
}

__device__ bool check(const unsigned char *qr,int pos,Seed w,I g) {
    // FILTERS
    return true;
}
extern "C" __global__ void screen(const unsigned char *qr, Seed *src, U size,
       U *result, U cap, U cut, U control) {
    U index=blockIdx.x*256+threadIdx.x;
    if(index>=size) return;
    Seed w=src[index];
    if(w.i>w.j){
        U h=w.i; w.i=w.j; w.j=h;
        h=w.a; w.a=w.b; w.b=h;
    }
    int pos=4*w.i+w.j;
    L scale=(L)w.T*w.k;
    if(!control && ((w.i+w.j)&1)==0 &&
        (w.a+w.b>=w.T || (L)(w.a+w.b)*w.k<=cut)) return;
    U tests=0;
    for(L g=1; control || 13*g<scale; ){
        for(int sign=-1;sign<=1;sign+=2){
            I value=(I)g*sign;
            tests++;
            if(!check(qr,pos,w,value)) continue;
            U r=atomicAdd(result,1U);
            if (r<cap){
                U* q=result+2+9*r;
                q[0]=pos; q[1]=w.a; q[2]=w.b; q[3]=w.T; q[4]=w.k;
                q[5]=(U)g; q[6]=g>>32; q[7]=(sign==1); q[8]=w.p;
            }
        }
        if(control || g>(scale-1)/(13ULL*w.p)) break;
        g*=w.p;
    }
    atomicAdd(result+1,tests);
}
"""


def filters():
    data = bytearray()
    lines = []
    for m in MODS:
        assert 1 < m < 50000
        lines.append(f'if(!pass<{m}>(qr+{len(data)},pos,w,g)) return false;')
        a = bytearray(m)
        for v in range(m//2+1):
            a[v*v % m] = 1
        data += a
    return CODE.replace('// FILTERS','\n    '.join(lines)), bytes(data)


def divisor_table(maximum):
    size = 3*maximum**2+1
    f = array('I',range(size))
    assert f.itemsize==4
    for p in range(isqrt(size-1),1,-1):
        # Each inserted value need only be a prime factor. Restrict to
        # primes using trial division here, independently of this table.
        if all(p%j for j in range(2,isqrt(p)+1)):
            f[p*p::p] = array('I',[p])*((size-1-p*p)//p+1)
    return f


def stop_at(i,m):
    return (m-1)//(2 if i in (0,3) else 1)


def blocks(lo,hi,f):
    # No congruence for v is assumed. Inspect every v in range.
    for m in range(lo,hi+1):
        for i in range(4):
            for u in range(1,stop_at(i,m)+1):
                for j in range(i+1,4):
                    if stop_at(j,m):
                        yield m,1,1,i,j,u,1,stop_at(j,m)
                h = abs(u+(-m,0,0,m)[i])
                while h>1:
                    p=f[h]
                    J=1
                    while h%p==0:
                        h//=p
                        J*=p
                    if m%p==0:
                        continue
                    for j in (i-1,i+1):
                        if not 0<=j<=3:
                            continue
                        maxv=stop_at(j,m*J)
                        for start in range(1,maxv+1,131072):
                            yield m,p,J,i,j,u,start,min(maxv,start+131071)


def quadratic(pos,a,b,n):
    # Return twice the coefficients from evaluations at -1, 0, +1.
    i,j=divmod(pos,4)
    assert 0<=i<j<4
    w=[None]*4
    w[i],w[j]=a,b
    t,r=[l for l in range(4) if w[l] is None]
    def at(z):
        w[t]=z
        w[r]=sum((1 if (l+r)%2 else -1)*w[l] for l in (i,j,t))
        c,x,y,d=w
        assert c+y==x+d
        return (2*x*y-(c+y)**2)*n*n-x*y*((x-y)*n+c*d)
    x,y,z=at(-1),at(0),at(1)
    return x+z-2*y,z-x,2*y


def integer_root(pos,a,b,T,k,g):
    # The unknown may be a multiple of 1/k in these units. Test in
    # original scaled units with an integer unknown instead.
    A,B,C0=quadratic(pos,k*a,k*b,k*T*(1+k*T*g))
    if A==0:
        return C0==0 if B==0 else C0%B==0
    disc=B*B-4*A*C0
    if disc<0:
        return False
    r=isqrt(disc)
    return r*r==disc and ((r-B)%(2*A)==0 or (r+B)%(2*A)==0)


def upload(dev,p,data):
    dev.call('cuMemcpyHtoD_v2',p,data,C.c_size_t(len(data)))


def fetch(dev,p,n):
    data=(U*n)()
    dev.call('cuMemcpyDtoH_v2',data,p,C.c_size_t(4*n))
    return list(data)


class Audit:
    def __init__(self,dev,cut,maximum,stop):
        self.dev,self.cut,self.stop=dev,cut,stop
        src,qr=filters()
        self.gen=dev.build(src,'enumerate')
        self.scr=C.c_void_p()
        dev.call('cuModuleGetFunction',C.byref(self.scr),dev.modules[-1],b'screen')
        self.qr=dev.alloc(len(qr))
        upload(dev,self.qr,qr)
        self.f=divisor_table(maximum)
        self.divs=dev.alloc(4*len(self.f))
        upload(dev,self.divs,self.f.tobytes())
        self.job=dev.alloc(32768*32)
        self.seeds=dev.alloc(CAPACITY*28)
        self.counts=dev.alloc(12)
        self.result=dev.alloc((MAX_OUT*9+2)*4)
        self.stats=[0]*4

    def screen(self,n,control=False):
        dev=self.dev
        dev.call('cuMemsetD32_v2',self.result,0,C.c_size_t(2))
        dev.launch(self.scr,((n+255)//256,1,1),
            [self.qr,self.seeds,U(n),self.result,U(MAX_OUT),U(self.cut),U(control)])
        found,tests=fetch(dev,self.result,2)
        assert found<=MAX_OUT and tests<=n*96 and found<=tests
        vals=fetch(dev,Q(self.result.value+8),found*9) if found else []
        accepted=[]
        for r in range(0,len(vals),9):
            pos,a,b,t,k,low,high,sign,p=vals[r:r+9]
            g=(low+(high<<32))*(1 if sign else -1)
            if not control and getenv('BF_POWER_DETAIL')=='1':
                n=k*t*(1+k*t*g)
                A,B,D=quadratic(pos,k*a,k*b,n)
                disc=B*B-4*A*D
                print('Final check',pos,k*a,k*b,n,'coefficients',A,B,D,
                      'disc',disc,'floor',isqrt(disc) if disc>=0 else None,flush=True)
            if integer_root(pos,a,b,t,k,g):
                accepted.append((pos,a,b,t,k,g))
        return tests,found,accepted

    def controls(self):
        data=array('I')
        expect=[]
        for s,x,y,n in [(7,5,5,10),(12,8,9,12),(28,24,21,12),
                        (117,91,75,-2730),(1160,1025,656,-309960)]:
            w=[s-y,x,y,s-x]
            for i in range(4):
                for j in range(i+1,4):
                    a,b=w[i],w[j]
                    k=abs(n-1)
                    data.extend((2,j,i,b,a,1,k))
                    expect.append((4*i+j,a,b,1,k,1 if n>0 else -1))
        upload(self.dev,self.seeds,data.tobytes())
        tests,hits,accepted=self.screen(len(expect),True)
        # The extra sign need not be a root. All five controls must pass
        # in their specified orientation, even after the input swap.
        assert tests==2*len(expect) and set(expect)<=set(accepted)
        print('Quadratic controls',len(expect),tests,hits,len(accepted),flush=True)

    def run(self,jobs):
        dev=self.dev
        assert 0<len(jobs)<=8*32768 and len(jobs)%8==0
        if monotonic()>=self.stop:
            raise TimeoutError('unfinished batch')
        upload(dev,self.job,jobs.tobytes())
        dev.call('cuMemsetD32_v2',self.counts,0,C.c_size_t(3))
        dev.launch(self.gen,(len(jobs)//8,1,1),
            [self.job,self.divs,self.counts,self.seeds,U(self.cut),U(CAPACITY)])
        n,one,bad=fetch(dev,self.counts,3)
        assert bad==0 and one<=n
        if n>CAPACITY:
            mid=len(jobs)//16*8
            assert mid
            self.run(jobs[:mid])
            self.run(jobs[mid:])
            return
        tests=hits=0
        if n:
            tests,hits,answers=self.screen(n)
            if answers:
                raise ArithmeticError(('unresolved',answers[:5]))
        for i,a in enumerate((n,one,tests,hits)):
            self.stats[i]+=a

    def group(self,lo,hi):
        self.stats=[0]*4
        jobs=array('I')
        slots=0
        for w in blocks(lo,hi,self.f):
            jobs.extend(w)
            slots+=w[-1]-w[-2]+1
            if len(jobs)==8*32768 or slots>=65000000:
                self.run(jobs)
                jobs=array('I')
                slots=0
        if jobs:
            self.run(jobs)
        return self.stats


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(getenv('BF_SEC','600'))
    lo=int(getenv('BF_MFROM','1'))
    hi=int(getenv('BF_POWER_GPU'))
    cut=int(getenv('BF_CUT','5000000'))
    assert 1<=lo<=hi<=3500 and 2*hi*hi<=cut<=40000000
    path=Path(__file__).with_name(f'power-gpu-{lo}-{hi}-{cut}.jsonl')
    save=getenv('BF_SAVE')=='1'
    if save and path.exists():
        raise FileExistsError(path)
    dev=Device()
    try:
        audit=Audit(dev,cut,hi,stop)
        audit.controls()
        total=[0]*4
        for first in range(lo,hi+1,25):
            last=min(hi,first+24)
            tick=monotonic()
            stats=audit.group(first,last)
            total=[a+b for a,b in zip(total,stats)]
            if save:
                with path.open('a',encoding='ascii') as stream:
                    stream.write(json.dumps([first,last]+stats,separators=(',',':'))+'\n')
            print('through',last,stats,total,round(monotonic()-start,2),flush=True)
            if last<hi:
                sleep((monotonic()-tick)*0.20)
        if (lo,hi,cut)==(1,100,20000):
            assert total[:3]==[1717540,336661,20169670]
        print('Completed GPU powers',lo,hi,cut,total,
              sha256(path.read_bytes()).hexdigest() if save else '',flush=True)
    finally:
        dev.close()
