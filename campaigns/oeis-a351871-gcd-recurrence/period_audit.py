# Independent period audit with custom Euclid and Brent cycle finding.
from hashlib import sha256
def advance(s):
    x,y=s
    a,b=s
    while b:a,b=b,a%b
    z,r=divmod(x+y,a)
    assert not r
    return y,z+a
def jump(s,n):
    for _ in range(n):s=advance(s)
    return s
def audit(s):
    power=p=1
    u=s
    v=advance(s)
    while u!=v:
        if power==p:
            u=v
            power*=2
            p=0
        v=advance(v)
        p+=1
        assert power<=2**20
    u=s
    v=jump(u,p)
    mu=0
    while u!=v:
        u=advance(u)
        v=advance(v)
        mu+=1
    C=[u]
    for _ in range(p-1):C.append(advance(C[-1]))
    assert len(set(C))==p and advance(C[-1])==u
    assert jump(s,mu+p)==u
    j=C.index(min(C))
    canon=C[j:]+C[:j]
    tag=sha256(str(canon).encode()).hexdigest()
    print(s,mu,p,u,min(C),max(C)[0],tag)
    return p,tag
if __name__=='__main__':
    p,h=audit((1,2))
    assert p==2901
    for s,d in [((70,207),53),((38,200),84)]:
        assert audit(s)==(p,h)
        z=jump(s,5000)
        assert z!=jump(z,d)
        print('countercheck',s,d,z,jump(z,d))
    for s,d in [((50,57),9),((58,85),9),((13,18),3),((542,6017),802),((52,378),12),((264,1037),29),((2,19),155)]:
        assert audit(s)[0]==d
