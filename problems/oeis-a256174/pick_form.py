"""Choose a short form whose constant term stays away from all integers."""
from itertools import product
from pathlib import Path
import json
import os
from math import sqrt
from time import monotonic
from contact import series,columns,deriv,Matrix,pol,reduced


def run(d,s,n,bound):
    path=Path(__file__).with_name(f"prime-forms-{d}-0-{d-6}.json")
    data=json.loads(path.read_text(encoding='ascii'))
    M,T=columns(s,d,n)
    assert [list(t) for t in T]==data["terms"]
    D=deriv(s,d,n,T)
    B=Matrix(data["forms"][1:])
    vals=[]
    a=2**(1/3)
    w=1/sqrt(2*bound)
    def vec(v):
        return [sum(float(x)*a**r for r,x in enumerate(v[j:j+3])) for j in range(0,len(v),3)]
    for i in range(B.rows):
        v=B.row(i).T
        b=vec(M*v)
        c=vec(D*v)
        assert b[:d]==[0]*d and c[:d-6]==[0]*(d-6)
        vals.append(b[d:d+4]+c[d-6:d-2])
    def score(A):
        b=A[1:4]
        c=A[4:8]
        return [u*w**(r+1) for r,u in enumerate(b)]+[u*w**r*4*bound**(-2/3) for r,u in enumerate(c)]
    mat=Matrix([[round(v*1000000) for v in score(A)] for A in vals])
    mult=int(os.getenv("BF_MULT","20000"))
    L=reduced(Matrix.hstack(mat,Matrix.eye(B.rows)*mult))
    best=[]
    for i,V in enumerate(L):
        u=[k//mult for k in V[-B.rows:]]
        z=list(map(int,Matrix([u])*B))
        val=[sum(k*x[j] for k,x in zip(u,vals)) for j in range(8)]
        dist=abs(val[0]-round(val[0]))
        if dist<1e-5:continue
        cost=sum(map(abs,score(val)))/dist
        best.append((cost,z,val,u))
    print('d',d,'bound',bound,flush=True)
    for cost,z,val,u in sorted(best)[:4]:
        print('score',round(cost,5),'norm',sum(map(abs,z)),'combination',u,'numbers',
              [round(x,5) for x in val],flush=True)


def export():
    data=json.loads(Path(__file__).with_name("prime-forms-10-0-4.json").read_text(encoding="ascii"))
    v=[0,-2,0,1,1,0,-1,1,-1,-2]
    row=list(map(int,Matrix([v])*Matrix(data["forms"])))
    assert sum(map(abs,row))==16998
    curves=series(18,True)
    coeffs=[[[str(u) for u in a] for a in c] for c in curves]
    form=[t+[r] for t,r in zip(data["terms"],row) if r]
    path=Path(__file__).with_name("prime-contact.json")
    assert not path.exists()
    path.write_text(json.dumps(dict(form=form,curves=coeffs))+"\n",encoding="ascii")
    print("exported",len(form),"terms",len(coeffs),"series")


def main():
    start=monotonic()
    assert __debug__
    if os.getenv("BF_EXPORT"):return export()
    bound=int(os.getenv("BF_PICK"))
    n=14
    s=series(n)
    for d in (8,9,10):
        run(d,s,n,bound)
        assert monotonic()-start<int(os.environ.get("BF_SEC","120"))
    print('completed',round(monotonic()-start,3))
