"""Feasibility probe of the continuous sixth-count relaxation, not a word test."""
from fractions import Fraction as F
from math import sin,cos,tau,sqrt
from random import Random
import os
from time import monotonic


S,N,D3=196,48620,2359850
M=2*S
L=F(5**22*17**13,2**59*11**12*13)
E=2*S**3-6*D3
W=tau/M


def target(d):
    h=(4*S**4-8*S*E+12*d*d)//48
    top=N**2*(N**4*(L+1/L-2)-N**2*S*S-h)
    Q=F(E,3)-F(d*d,M)
    t=(top-F(M**6,23040)+M**3*Q/96-Q**2/16)*48/M
    return float(Q),float(t)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def series(d,k,count,seeds,deadline):
    Q,T=target(d)
    h=[1/j for j in range(1,k+1)]
    basis=[[sin(j*tau*i/count) for j in range(1,k+1)]+
           [cos(j*tau*i/count) for j in range(1,k+1)] for i in range(count)]
    der=[[W*(j+1)*b[k+j] for j in range(k)]+
         [-W*(j+1)*b[j] for j in range(k)] for b in basis]
    # Linear conditions on the two coefficient vectors.
    base=[W*N*d/M*j/dot(h,h) for j in h]+[-d/M/k]*k
    norm=sqrt(2*Q/M-dot(base,base))
    G=list(range(1,k+1))*2
    def project(v):
        a=dot(v,h)/dot(h,h)
        b=sum(v[k:])/k
        z=[v[j]-a*h[j] for j in range(k)]+[x-b for x in v[k:]]
        c=norm/sqrt(dot(z,z))
        return [x+c*y for x,y in zip(base,z)]
    def score(v,grad=False):
        R=6*M/W**2
        value=[dot(v,b) for b in basis]
        slopes=[dot(v,b) for b in der]
        rr=R*sum((x/n)**2 for x,n in zip(v,G))
        s=rr+M/count*sum(x**4 for x in value)
        slope=max(abs(x) for x in slopes)
        err=(s-T)/T
        bad=[(b,(x-.94 if x>0 else x+.94)) for b,x in zip(der,slopes) if abs(x)>.94]
        loss=err**2+sum(r*r for b,r in bad)/count
        if not grad:return loss,slope,err
        g=[2*R*x/n**2 for x,n in zip(v,G)]
        for x,b in zip(value,basis):
            c=4*M/count*x**3
            for i in range(2*k):g[i]+=c*b[i]
        g=[x*2*err/T for x in g]
        for b,r in bad:
            for i in range(2*k):g[i]+=2*r/count*b[i]
        return loss,g
    rnd=Random(761+d)
    best=(float('inf'),)
    for i in range(seeds):
        v=project([rnd.gauss(0,1)/n for n in G])
        step=200.
        for j in range(600):
            if monotonic()>deadline:raise TimeoutError
            loss,g=score(v,True)
            if loss<1e-24:break
            a=project([x-step*y for x,y in zip(v,g)])
            if score(a)[0]<loss:
                v=a
                step=min(step*1.22,30000.)
            else:step*=.5
            if step<1e-10:break
        best=min(best,(*score(v),v))
        if best[0]<1e-22:break
    _,slope,err,v=best
    # Exact norm and mean calculations up to floating-point rounding.
    assert abs(M/2*dot(v,v)-Q)<1e-6
    assert abs(sum(v[k:])+d/M)<1e-7
    assert abs(dot(v,h)/W*M-N*d)<1e-4
    assert abs(sum(dot(v,b)**2 for b in basis)*M/count-Q)<1e-6
    def dy(phi):
        return sum(W*(j+1)*(v[j]*cos(phi*(j+1))-v[k+j]*sin(phi*(j+1)))
                   for j in range(k))
    def y(phi):
        return sum(v[j]*sin(phi*(j+1))+v[k+j]*cos(phi*(j+1)) for j in range(k))
    def primitive(phi):
        return sum((-v[j]*cos(phi*(j+1))+v[k+j]*sin(phi*(j+1)))/(W*(j+1))
                   for j in range(k))
    mesh=8192
    peak=max(abs(dy(tau*j/mesh)) for j in range(mesh))
    margin=sum(abs(x)*n*n for x,n in zip(v,G))*W*tau/(2*mesh)
    T2=M/mesh*sum(y(tau*j/mesh)**4+12*primitive(tau*j/mesh)**2 for j in range(mesh))
    assert abs(T2/T-(1+err))<1e-10
    print('delta',d,'Q,T',Q,T,'sample maximum slope, relative T error',slope,err,flush=True)
    print('dense slope estimate, margin, T',peak,margin,T2,flush=True)
    print('parameters',v,flush=True)


def main():
    assert __debug__
    assert E==899972
    assert int(target(14)[1])==13349998349
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    k=int(os.environ['BF_PROFILE220'])
    assert 3<=k<=24
    for d in (14,16,18):
        series(d,k,8*k,8,stop)
    print('Continuous probe complete',round(monotonic()-start,2))
