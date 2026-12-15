"""Two 11 blocks for the cofactor 3, p=5. All remaining runs are light.
Finite e, or exp=0 meaning e>=h. Exact four-frontier feasibility test.
"""
import os
from math import gcd
from time import monotonic
from collections import Counter

def transpose(a):
    x,y,z,t=a
    return x,z,y,t

def product(a,b):
    x,y,z,t=a
    i,j,k,l=b
    return x*i+y*k,x*j+y*l,z*i+t*k,z*j+t*l

def concatenate(a,b):
    n,x,y,u,v=a
    m,f,g,h,i=b
    if n%2:f,g,h,i=g,f,i,h
    return n+m,x+f,y+g,u+h+x*g,v+i+y*f

def reverse(a):
    n,x,y,u,v=a
    return (n,x,y,v,u) if n%2 else (n,y,x,u,v)

def solve(exp,h,sg,stop,limit,*,single=False,extra=False,adaptive=False,rate=3000,prime=5,lights=False):
    p=prime
    assert p==5 or (single and p==2)
    grid=p**(exp or h)
    least=3*(3*grid+sg)
    t=least if exp else 3*sg
    P=p**(max(128,8*exp) if exp else h)
    assert 0<rate<=3000
    ceiling=(rate*grid+999)//1000
    m0=(t*t+1,t,t,t*t)
    w0=(2,grid,grid,grid**2,0)
    counts=Counter()
    path=[]
    def walk(M,w,L,D,N,z,R,J,sign,nums,depth):
        # Each arm reads toward the gap. Once joined, only M,w remain,
        # with L,R the two exterior bounds. sign = -1 at the original left.
        counts['nodes']+=1
        if depth>counts['depth']:counts['depth']=depth
        if counts['nodes']%4096==0 and (monotonic()>stop or counts['nodes']>limit):
            raise TimeoutError(('node or time limit',counts,path[-8:]))
        if exp and max(L,R,D,J)>grid:return
        n,x,y,u,v=w
        k=n+bool(L)+bool(R)+(z[0]+1 if N else 0)
        s=3*grid if not exp else 3*grid-int(sg<0)-max(1,(k-1)//2)
        s=min(s,ceiling)
        bound=(2*s*s+s-1)//4
        if max(x,y)>s or max(x,y)>=3*grid or max(u,v)>bound:return
        if not L and max(x*s-v,y*s-u)>bound:return
        if N:
            m,f,g,a,b=z
            if not R and max(f*s-b,g*s-a)>bound:return
            if x+y+f+g>2*s:return
            # Gap parity unknown. Omitting its contributions only reduces counts.
            if not any(max(x+i,y+j)<=min(3*grid-1,s) and
                       max(u+c+x*j,v+d+y*i)<=bound
                       for i,j,c,d in [(f,g,b,a),(g,f,a,b)]):return
        elif not R and max(x*s-u,y*s-v)>bound:return
        # Denominator bounds for the four boundaries ordered exterior,
        # interior, other exterior, other interior. A closed exterior
        # contributes only its zeroth coordinate.
        if N:
            vec=(L,D,R,J)
            a=M[0]*N[0]
            terms=[L*M[2]*N[0],D*M[1]*N[0],R*N[2]*M[0],J*N[1]*M[0]]
            mm=(M[0],D*M[1],L*M[2],L*D*M[3])
            nn=(N[0],J*N[1],R*N[2],R*J*N[3])
            shared=gcd(P,mm[3]*nn[0],mm[0]*nn[3],
                       gcd(*mm[1:])*gcd(*nn[1:]))
        else:
            vec=(L,R)
            a=M[0]
            terms=[L*M[2],R*M[1]]
            shared=gcd(P,L*R*M[3])
        if a%gcd(shared,*terms):return
        if not N and not L and not R:
            if x==y and nums>=least:raise ArithmeticError(('terminal',path))
            return
        if not a%P:
            raise ArithmeticError(('precision',counts.copy(),depth,path.copy()))
        # Prefer a single-coordinate term attaining the least valuation.
        # If a mixed term dominates all singles, expand an end on it.
        vals=[gcd(P,j) for j in terms]
        ix=min((i for i,d in enumerate(vec) if 0<d<=grid),
               key=lambda i:(vals[i],vec[i],i))
        sizes=None
        if extra and not any(j[3]==1 for j in path):
            if not L and not R:return
            if not ((x+grid<=s and ((L and u+grid*y<=bound) or (R and v+grid*y<=bound))) or
                    (y+grid<=s and ((L and v+grid*x<=bound) or (R and u+grid*x<=bound)))):return
        if not N:
            def room(w,closed):
                n,x,y,u,v=w
                val=min(s-y,(bound-v)//x)
                if closed and s>x:val=min(val,(bound-y*s+v)//(s-x))
                return val
            sizes=[room(w,not R),room(reverse(w),not L)]
            need=gcd(P,a)*vec[ix]
            # Give the shorter end precedence when it can affect
            # the residue classes of the wider end.
            if adaptive and 0<vec[1-ix]<=grid and vals[1-ix]<need:
                ar=gcd(P,a)
                score=[max(0,sizes[i])*vec[i]*ar//max(ar,gcd(shared,terms[1-i],vec[i]*a))
                       for i in (0,1)]
                if score[1-ix]<score[ix]:ix=1-ix
            size=sizes[ix]
        if N and ix>=2:
            M,N,w,z,L,D,R,J,sign=N,M,z,w,R,J,L,D,-sign
            ix-=2
            terms=terms[2:]+terms[:2]
            n,x,y,u,v=w
        elif not N and ix:
            M,w,L,R,sign=transpose(M),reverse(w),R,L,-sign
            ix=0
            terms=terms[::-1]
            n,x,y,u,v=w
        d=D if ix else L
        assert 1<=d<=grid
        if ix:walk(M,w,L,p*D,N,z,R,J,sign,nums,depth+1)
        else:walk(M,w,p*L,D,N,z,R,J,sign,nums,depth+1)
        H=gcd(shared,d*a,*(term for i,term in enumerate(terms) if i!=ix))
        y0=-t*terms[ix]
        factor=gcd(a,H)
        if y0%factor:return
        step=H//factor
        first=(y0//factor*pow(a//factor,-1,step))%step
        unit=grid//d
        room=s-(x if ix and not n%2 else y)
        if N:room=min(room,2*s-x-y-z[1]-z[2])
        else:room=min(room,size)
        hi=room//unit
        if first==0:first=step
        if first>hi:return
        counts['width']=max(counts['width'],1+(hi-first)//step)
        if 1+(hi-first)//step>limit:raise ArithmeticError(('width',counts,sg,exp,w,z,L,R,D,J,d,step,sign,first,path.copy()))
        for j in range(first,hi+1,step):
            if j%p==0:continue
            nm=min(least,nums*j)
            dig=(j,d*t,d*t,0)
            val=(1,j*unit,0,0,0)
            path.append((sign,ix,j,d))
            if ix:
                assert N
                B=product(M,dig)
                bw=concatenate(w,val)
                if d>=J:
                    Q=product(B,transpose(N))
                    qw=concatenate(bw,reverse(z))
                    counts['join']+=1
                    walk(Q,qw,L,0,None,None,R,0,sign,nm,depth+1)
                walk(B,bw,L,p,N,z,R,J,sign,nm,depth+1)
            else:
                B=product(dig,M)
                bw=concatenate(val,w)
                a1,b1,c1,d1=B
                walk((a1+sign*c1,b1+sign*d1,0,0),bw,0,D,N,z,R,J,sign,nm,depth+1)
                walk(B,bw,1 if single and not lights else p,D,N,z,R,J,sign,nm,depth+1)
            path.pop()
    if single:walk(m0,w0,p,0,None,None,p,0,-1,1,0)
    else:walk(m0,w0,p,p,m0,w0,p,p,-1,1,0)
    return counts


def main():
    assert __debug__
    h=int(os.environ['BF_DOUBLE'])
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','60'))
    cap=int(os.getenv('BF_NODES','2000000'))
    fails=[]
    for sg in (1,-1):
        for e in range(h if os.getenv('BF_ALL') else 1):
            if os.getenv("BF_LIST") and sg*e not in map(int,os.environ["BF_LIST"].split()):continue
            if monotonic()>stop:raise TimeoutError("unfinished scan")
            try:
                stats=solve(e,h,sg,stop,cap,single=bool(os.getenv("BF_SINGLE")),extra=bool(os.getenv("BF_EXTRA")),adaptive=bool(os.getenv("BF_ADAPT")),rate=int(os.getenv("BF_RATE","3000")),prime=int(os.getenv("BF_BASE","5")),lights=bool(os.getenv("BF_LIGHTS")))
                print('double',sg,e,h,stats,round(monotonic()-start,3),flush=True)
            except (ArithmeticError,TimeoutError) as err:
                if not os.getenv("BF_SCAN"):raise
                fails.append((sg,e))
                print("pending",sg,e,str(err)[:120],flush=True)
    if fails:raise RuntimeError(('not certified',fails))
    print('Completed double',h,flush=True)
