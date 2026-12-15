"""Select a cubic certificate by simultaneous approximation in a contact lattice."""
from decimal import Decimal as D, localcontext
from math import sqrt
import json,os
from pathlib import Path
from time import monotonic
from sympy import Matrix
from contact3 import tab
from contact import reduced


def eval_rows(m,B,alpha):
    S=B*m.T
    def val(x):
        return D(int(x.p))/D(int(x.q))
    return [[val(a)+alpha*(val(b)+alpha*val(c)) for a,b,c in
             zip(row[::3],row[1::3],row[2::3])] for row in S.tolist()]


def score(rows,m):
    return [sum(abs(x) for x in y) for y in rows]


def estimate(vals,d,levels,bound):
    w=1/sqrt(2*bound)
    h=bound**(-11/3)
    a,b,c=levels
    return ([float(x)*w**(j-d) for j,x in enumerate(vals[0]) if d<j<=d+5]+
            [float(x)*w**(j-d)*h/3 for j,x in enumerate(vals[1]) if b<=j<=b+6]+
            [float(x)*w**(j-d)*h*h/54 for j,x in enumerate(vals[2]) if c<=j<=c+6])


def find(d,levels,bound,norm,save):
    T,M=tab(d+5,d)
    path=Path(__file__).with_name('cubic-forms-'+str(d)+'-'+'-'.join(map(str,levels))+'.json')
    data=json.loads(path.read_text(encoding="ascii"))
    assert T==data["terms"]
    B=Matrix(data["forms"])
    assert B.rows>0
    with localcontext() as ctx:
        ctx.prec=75
        a=D(2)**(D(1)/D(3))
        values=list(zip(*(eval_rows(m,B,a) for m in M)))
    print("forms",B.rows,"bound",bound,"d",d,flush=True)
    vals=[estimate(u,d,levels,bound) for u in values]
    mult=10**12
    A=Matrix([[round(x*mult) for x in v] for v in vals])
    costs=[max(1,round(mult*norm*sum(abs(int(x)) for x in B.row(j)))) for j in range(B.rows)]
    L=reduced(Matrix.hstack(A,Matrix.diag(*costs)))
    print("reduced",flush=True)
    best=[]
    for V in L:
        u=[k//l for k,l in zip(V[-B.rows:],costs)]
        v=list(map(int,Matrix([u])*B))
        c=sum(t*X[0][d] for t,X in zip(u,values))
        dist=float(abs(c-round(c)))
        if dist<1e-8:continue
        e=[sum(t*Y[j] for t,Y in zip(u,vals)) for j in range(A.cols)]
        height=sum(map(abs,v))
        parts=[sum(map(abs,j)) for j in (e[:5],e[5:12],e[12:])]
        cost=(sum(parts)+height*norm)/dist
        best.append((cost,dist,height,parts,u,v,c))
    for cost,dist,height,parts,u,v,c in sorted(best)[:4]:
        print(round(cost,6),round(float(c),6),height,[round(x,6) for x in parts],flush=True)
    if save and best:
        i=sorted(best)[0]
        path=Path(__file__).with_name(f"choice-{d}-{bound}-{norm}.json")
        assert not path.exists()
        path.write_text(json.dumps([t+[r] for t,r in zip(T,i[5]) if r])+"\n",encoding="ascii")


def main():
    start=monotonic()
    if os.getenv("BF_EXPORT")=="1":
        from puiseux import series
        form=json.loads(Path(__file__).with_name("choice-18-1000000-1e-08.json").read_bytes())
        assert sum(abs(t[-1]) for t in form)==3046552
        curves=[[[str(u) for u in a] for a in c] for c in series(26,True)]
        path=Path(__file__).with_name("unit-contact.json")
        assert not path.exists()
        path.write_text(json.dumps(dict(form=form,curves=curves))+"\n",encoding="ascii")
        print("exported",len(form),len(curves))
        return
    d=int(os.environ["BF_PICK3"])
    levels=list(map(int,os.getenv("BF_LEVELS",f"{d},{d-7},{d-14}").split(",")))
    assert __debug__ and 12<=d<=22
    find(d,levels,int(os.getenv("BF_CUTOFF","1000000")),float(os.getenv("BF_WEIGHT","1e-8")),os.getenv("BF_SAVE")=="1")
    print("completed",round(monotonic()-start,3))
    assert monotonic()-start<int(os.environ.get("BF_SEC","240"))
