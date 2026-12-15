"""Enumeration in a reduced lattice basis using interval arithmetic.
All decisions in the candidate finder are integer operations.
"""
from array import array
from collections import Counter
import ctypes as C
from functools import lru_cache
from hashlib import sha256
import json
from math import prod, floor, ceil
import os
from pathlib import Path
from time import monotonic, sleep
from sympy import Matrix
import audit_sieve as sieve
from band_cuda import Device, U, Q

scale=sieve.S
log_floor=lru_cache(None)(sieve.log_int)
BUFFER=250000
MAXDIM=9

KERNEL=r"""
typedef long long I;
typedef unsigned long long L;
typedef unsigned U;
extern "C" __global__ void lattice(I *data,U dim,L start,U size,I *out,U capacity){
    U offset=blockIdx.x*blockDim.x+threadIdx.x;
    if(offset>=size) return;
    L i=start+offset;
    I b=data[0],P=data[1],minimum=data[2],slack=data[3];
    I* low=data+4;
    I* width=low+dim;
    I* val=width+dim;
    I* mat=val+dim;
    I c[9],w[9];
    for (U j=0;j<dim;j++) {
        c[j]=low[j]+(I)(i%(L)width[j]);
        i/=(L)width[j];
    }
    // s first, then check the nearly cancelled linear form.
    I s=0,z=0;
    for (U j=0;j<dim;j++){
        s+=c[j]*mat[j*(dim+1)+dim-1];
        z+=c[j]*mat[j*(dim+1)+dim];
    }
    if(s<minimum || s>=b || z>slack || z< -2*s*s*s-slack) return;
    I u=2*s-P, v=2*b+2-2*s;
    I k=u<v ? u:v;
    if(k<4) return;
    for(U l=0;l+1<dim;l++){
        I a=0;
        for(U j=0;j<dim;j++) a+=c[j]*mat[j*(dim+1)+l];
        if(a>val[l]*(k-1) || a< -val[l]*(k-1)) return;
        w[l]=a;
    }
    w[dim-1]=s;
    U r=atomicAdd((U*)out,1U);
    if(r<capacity){
        for(U j=0;j<dim;j++) out[1+r*dim+j]=w[j];
    }
}
"""


def setup(B):
    N=B*(B+1)
    fs=sieve.factors(N)
    P=sum((p**e-1)*(1+(2*p*p>3*B+1)) for p,e in fs.items())
    minimum=max(p**e for p,e in fs.items())
    k=(2*B+2-P)//2
    return N,fs,P,minimum,k


def plan(B,N,fs,P,minimum,k):
    # Same initial log lattice as audit_sieve. The enumeration below
    # uses a right inverse instead of the ball's Gram decomposition.
    m=B-1
    e=list(fs.values())
    H=48*N**2
    dims=len(fs)+1
    assert dims<=MAXDIM and 2<=B<=10000
    widths=[(k-1)*j for j in e]+[m]
    E=H*N*sum(widths[:-1])
    R=scale*m**3+E
    logs=[H*N*log_floor(p) for p in fs]+[(m*m-H)*scale]
    steps=[R//a for a in widths]
    basis=Matrix([[int(i==j)*a for j,a in enumerate(steps)]+[v] for i,v in enumerate(logs)])
    A,U0=basis.lll_transform()
    assert U0*basis==A and abs(U0.det())==1
    inv=A.T*(A*A.T).inv()
    assert A*inv==Matrix.eye(dims)
    bounds=[]
    lo=max(minimum,(P+5)//2)
    hi=B-1
    if lo>hi:
        return None
    cross=(2*B+2+P)//4
    ends=[s for s in (lo,hi,cross,cross+1) if lo<=s<=hi]
    for col in inv.T.tolist():
        radius=sum(abs(w)*a*t for w,a,t in zip(col,steps,e))
        up=[]
        down=[]
        for s in ends:
            c=col[-2]*steps[-1]*s
            r=abs(col[-1])*R+radius*(min(2*B+2-2*s,2*s-P)-1)
            up.append(c+r)
            down.append(c-r)
        l,h=int(ceil(min(down))),int(floor(max(up)))
        assert l-1<min(down)<=l and h<=max(up)<h+1
        bounds.append((l,h))
    if any(u<l for l,u in bounds):
        return None
    offsets=[l for l,u in bounds]
    count=[u-l+1 for l,u in bounds]
    size=prod(count)
    assert 0<size<2**63
    # Undo centering after reduction, then round each last coordinate
    # down to an integer in units of scale. Budget for every lost unit.
    weights=[max(abs(l),abs(u)) for l,u in bounds]
    slack=(E+scale-1)//scale+sum(weights)
    mat=[list(map(int,row))+[int(a[-1])//scale-m*m*int(row[-1])]
         for row,a in zip(U0.tolist(),A.tolist())]
    for row in zip(*mat):
        assert sum(abs(a)*r for a,r in zip(row,weights))<2**61
    assert slack<2**61 and max(weights)<2**60
    data=array('q',[B,P,minimum,slack]+offsets+count+e+[0]+sum(mat,[]))
    assert data.itemsize==8
    return data.tobytes(),size,E,logs


class Boxes:
    def __init__(self,d):
        self.d=d
        self.func=d.build(KERNEL,'lattice')
        self.buf=d.alloc((1+MAXDIM*BUFFER)*8)
        self.data=d.alloc(4096)

    def rows(self,plan,B,fs,stop,stats):
        if plan is None:
            return
        data,size,E,logs=plan
        assert len(data)<4096
        self.d.call('cuMemcpyHtoD_v2',self.data,data,C.c_size_t(len(data)))
        dim=len(fs)+1
        stats['slots']+=size
        def interval(base,n):
            if monotonic()>stop:
                raise TimeoutError(('incomplete lattice',B,base,size))
            self.d.call('cuMemsetD32_v2',self.buf,0,C.c_size_t(2))
            self.d.launch(self.func,((n+255)//256,1,1),
                          [self.data,U(dim),Q(base),U(n),self.buf,U(BUFFER)])
            count=U()
            self.d.call('cuMemcpyDtoH_v2',C.byref(count),self.buf,C.c_size_t(4))
            num=count.value
            assert num<=n
            if num>BUFFER:
                yield from interval(base,n//2)
                yield from interval(base+n//2,n-n//2)
                return
            if num:
                block=(C.c_int64*(num*dim))()
                self.d.call('cuMemcpyDtoH_v2',block,Q(self.buf.value+8),C.c_size_t(8*num*dim))
                for j in range(0,num*dim,dim):
                    w=block[j:j+dim]
                    s=w[-1]
                    z=sum(a*b for a,b in zip(w,logs))-(B-1)**2*s*scale
                    if -2*scale*s**3-E<=z<=E:
                        stats['tested']+=1
                        yield s,tuple(w[:-1])
        chunk=30000000
        for base in range(0,size,chunk):
            yield from interval(base,min(size-base,chunk))

from math import isqrt
from fractions import Fraction


def quick_rows(N,s,u,v):
    if u<=v:
        return
    M=u*v
    n=N*N
    A=n*(n*(u-v)**2-s*s*M)
    B=N*n*(u*u-v*v)-2*s*n*M
    if A<0 or B<0:
        return
    g=n-s*s
    # h>=g A/(n M) and h >= A/M - A²/(2g s² M²).
    hmin=max(1,-((-g*A)//(n*M)),-((A*A-2*g*s*s*M*A)//(2*g*s*s*M*M)))
    hmax=A//M
    if hmin>hmax:
        return
    s2=s*s
    s4=s2*s2
    tmax=(s-1)//2
    dmin=max(0,-((-B*g)//(M*n)),-((tmax**2-s4-4*hmin)//(4*s)))
    dmax=min(s**3//3,B//M,(4*hmax+s4)//(4*s))
    for d in range(dmin+dmin%2,dmax+1,2):
        left=max(0,s4+4*(hmin-s*d))
        right=min(tmax**2,s4+4*(hmax-s*d))
        if left>right:
            continue
        first=isqrt(left-1)+1 if left else 0
        for t in range(first+(s-first)%2,isqrt(right)+1,2):
            h=(t*t+4*s*d-s4)//4
            X=A-h*M
            if 2*g*X*s2>M*h*h or 16*s2*n*X<M*(16*h*h-h*s4):
                continue
            j=(A+N*(B-d*M))//(N*M)
            lo=max(-d,-N*t-j)
            hi=min(d,-N*t+j)
            if lo>hi:
                continue
            if (s4-t*t-2*s*(d+lo))*(s2-1)<3*(d-hi)**2:
                continue
            if (s4-t*t-2*s*(d-hi))*(s2-1)<3*(d+lo)**2:
                continue
            yield d,t,h


def tables(fs,k):
    return [[p**j for j in range((k-1)*e+1)] for p,e in fs.items()]


def inspect(B,fs,rows,k,stats,compare):
    N=B*(B+1)
    powers=tables(fs,k)
    for s,es in rows:
        u=prod(p[z] for p,z in zip(powers,es) if z>0)
        v=prod(p[-z] for p,z in zip(powers,es) if z<0)
        cand=list(quick_rows(N,s,u,v))
        if compare:
            ref=[r[:3] for r in sieve.moment(N,s,Fraction(u,v)) if 2*r[1]<s]
            assert cand==ref,(B,s,u,v,cand,ref)
        if cand:
            stats['pending']+=1
            yield s,es,cand


def control(boxes,stop):
    for B in (35,104,153,175,189,203):
        N,fs,P,m,k=setup(B)
        t=monotonic()
        exact={(s,tuple(es.values())) for s,es in sieve.enclosure(B,N,fs,k)
              if s>=m and min(2*s-P,2*B+2-2*s)>=max(4,1+max((abs(z)+fs[p]-1)//fs[p]
                                                             for p,z in es.items()))}
        cpu=monotonic()-t
        t=monotonic()
        stats=Counter()
        candidates=list(boxes.rows(plan(B,N,fs,P,m,k),B,fs,stop,stats))
        assert len(candidates)==len(exact) and set(candidates)==exact
        print('Control',B,stats['slots'],len(exact),round(cpu,4),round(monotonic()-t,4),flush=True)


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','180'))
    lo=int(os.getenv('BF_FROM','201'))
    hi=int(os.getenv('BF_BOX'))
    assert 2<=lo<=hi<=10000
    d=Device()
    try:
        boxes=Boxes(d)
        if os.getenv('BF_DIRECT'):
            control(boxes,stop)
        total=Counter()
        for B in range(lo,hi+1):
            N,fs,P,m,k=setup(B)
            if m>=B or k<4:
                continue
            stats=Counter()
            pl=plan(B,N,fs,P,m,k)
            t=monotonic()
            rows=boxes.rows(pl,B,fs,stop,stats)
            candidates=sorted(inspect(B,fs,rows,k,stats,os.getenv('BF_COMPARE')=='1'))
            if os.getenv('BF_SAVE')=='1':
                path=Path(__file__).with_name(f'box-{lo}-{hi}.jsonl')
                with path.open('x' if not total else 'a',encoding='ascii') as out:
                    out.write(json.dumps([B,list(fs),dict(stats),candidates],separators=(',',':'))+'\n')
            total.update(stats)
            if stats['slots']>1000000 or B==hi:
                print(B,dict(stats),round(monotonic()-t,3),flush=True)
        print('Completed',lo,hi,total,round(monotonic()-start,3),flush=True)
    finally:
        d.close()
