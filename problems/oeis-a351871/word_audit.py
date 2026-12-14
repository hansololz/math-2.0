"""Independent rational lap and forward modular checks for words.md.
No cycle finding or basis construction from local_words.py or balanced.py.
"""
from math import gcd,prod
from pathlib import Path
from functools import lru_cache
from sympy import Matrix,eye,Rational,factorint,primerange,symbols,expand

W="231"+"211"*5
cases={"213":([2,3,5],True),"213211":([2,3,5],False),
       "231":([2,3,5],False),W:([2,3,13,151],True)}

def algebra(word):
    A=eye(3)
    phases=[]
    for g in map(int,word):
        phases.append(A)
        r=Rational(1,g)
        A=Matrix([[0,1,0],[r,r,g],[0,0,1]])*A
    inv=A.inv()
    assert all(v.is_integer for v in inv)
    T=inv[:2,:2]
    D=abs(int((eye(2)-T).det()))
    c=(eye(2)-A[:2,:2]).inv()*A[:2,2]
    G=prod(map(int,word))
    assert abs(T.det())==G and T.charpoly().as_poly().is_irreducible
    point=Matrix([c[0],c[1],1])
    assert A*point==point
    M=set(factorint(D*G))
    for B in phases:
        x,y,z=B*point*D
        assert z==D and x.is_integer and y.is_integer and (x or y)
        M.update(factorint(gcd(int(x),int(y))))
    assert sorted(M)==cases[word][0]
    X,Y=symbols("X Y")
    v=Matrix([X,Y])
    def Q(u):return u.row_join(T*u).det()
    assert expand(Q(T*v)-T.det()*Q(v))==0
    if word=="213":
        assert tuple(c)==(-24,-10)
        assert expand(Q(v)-2*X**2-X*Y+9*Y**2)==0
        a,b=0,2
        for j in [2,6,4,24,7,23,13,9,11,16,8,17]:
            assert a*5+b==j
            for g in (2,1,3):
                assert a or b
                a,b=b,(g+pow(g,-1,5)*(a+b))%5
        assert (a,b)==(0,2)
    print(word,'T',list(T),'G',G,'D',D,'fixed',list(c),'primes',sorted(M))
    return inv

def forward(word,m):
    # Enumerate all legal modular lifts of every prescribed step.
    @lru_cache(None)
    def update(g,x,y):
        f=gcd(m,g)
        if gcd(x,y,m)!=f:return ()
        q=m//f
        z0=(((x+y+g*g)//f)*pow(g//f,-1,q))%q
        return tuple((y,z) for z in range(z0,m,q))
    def step(pt):
        s={pt}
        for g in map(int,word):
            s={image for x,y in s for image in update(g,x,y)}
            if not s:break
        return s
    # The inverse is single-valued. Peel vertices lacking a predecessor
    # to get a spanning set of arbitrarily long inverse paths.
    S={(x,y) for x in range(m) for y in range(m)}
    edges={pt:step(pt) for pt in S}
    assert len(set().union(*edges.values()))==sum(map(len,edges.values()))
    it=0
    while True:
        h=set().union(*(edges[pt] for pt in S))
        if h==S:break
        S=h
        it+=1
    print('mod',m,'rounds',it,'survivors',len(S),'example',min(S,default=None),flush=True)
    return min(S,default=None)

def run(word):
    inv=algebra(word)
    good=True
    residues={}
    for p in cases[word][0]:
        m=p if str(p) not in word or p>=5 else p*p
        x=forward(word,m)
        if x is None:good=False
        else:residues[m]=x
    assert good==cases[word][1]
    return inv,residues

def euclid(x,y):
    while x:x,y=y%x,x
    return y

def replay(x,y,w,k):
    assert x>0 and y>0
    for i in range(k):
        for digit in w:
            g=euclid(x,y)
            assert g==int(digit)
            x,y=y,g+(x+y)//g
    return x,y

def examples():
    for name in ('balanced.txt','balanced_crt.txt'):
        vals=Path(name).read_text(encoding='utf16').splitlines()
        done=0
        for line in vals:
            if line.startswith('unfinished'):continue
            k,x,y,trial=map(int,line.split())
            assert trial>0
            u,v=replay(x,y,"213",k)
            Q=lambda a,b:2*a*a+a*b-9*b*b
            assert Q(x+24,y+10)==(-6)**k*Q(u+24,v+10)
            done+=1
        print(name,'passed',done,'last k',k,'seed digits',len(str(x)),len(str(y)))
        if name=='balanced_crt.txt':assert k==1000 and done==12

if __name__=='__main__':
    assert __debug__
    for w in cases:run(w)
    examples()
