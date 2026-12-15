"""Transfer the group 366..385 profile to inputs inside its effective envelope."""
from mid import collect
from itertools import product


def effective(x):
    s,k,K,n,E=x[:5]
    return s,max(k,8+max(map(abs,x[11:14]))),K,n,E


def profile(data,g,j):
    caps=[]
    for s,k,K,n,E in data:
        r=max(0,abs(n)-g)
        if j+r<=K and k<=K:
            caps.append((2*s-max(k,j+r),s-max(0,r-1)//2,E))
    return tuple(map(max,zip(*caps))) if caps else (-1,0,0)


def differences(x,base):
    s,k,K,n,E=x
    misses=set()
    for g in range(10):
        for j in range(K+1):
            a=profile([x],g,j)
            b=base[g,j]
            for i,(u,v) in enumerate(zip(a,b)):
                if u>v:
                    misses.add((i,j-g,u-v))
    return sorted(misses)


def fees():
    # Pure high strings with *ordinary* excess at most 100.
    t=81510//19
    strings=[]
    for k in range(1,6):
        for w in product(range(1,6),repeat=k):
            c=19*sum(w)-k
            if c>100:
                continue
            x,y=1,0
            for a in w:x,y=(a*x+t*y)%19,t*x%19
            if x==0:strings.append((w,c))
    assert min(c for w,c in strings)==74
    print('cheap separators',strings)
    def cost(w):
        paid=[1,2,8,30,60]
        for a in w:
            r=a*19
            for i,p in enumerate((2,3,5,11,13)):
                if r%p==0:
                    paid[i]-=(p-1)*min((1,1,2,3,5)[i],r//p)
        return 19*sum(w)-len(w)+sum(max(0,u) for u in paid)
    joint=min((cost(w+x+y+z),(w,x,y,z)) for (w,_),(x,_),(y,_),(z,_) in product(strings,repeat=4))
    print('joint',joint)
    assert joint[0]==395 and len(strings)==2
    for r in range(19,285,19):
        assert cost((r//19,))-101>=max(18*min(4,r//19),17*min(6,r//19))
    assert 3*72+102+101>395


def transfer385(data):
    """A first missing node has j-g at most 59, see case285.md."""
    # Window.cs output for BF_RC=366 BF_EC=385.
    minima=[0,18,None,None,75,139,95,108,121,124,134,138,145,151,169,169,170,
            179,184,191,191,207,210,217,220,228,226,240,236,251,242,262,253,
            271,271,274,292,284,298,291,317,292,353,308,322]
    assert len(minima)==45
    assert all(c is None or c>=7*j for j,c in enumerate(minima))
    assert 385//7+(385-101)//72+1==59
    old=[effective(x) for x in data if 366<=2*x[0]-x[1]<=385]
    assert len(old)==132 and max(s for s,*_ in old)==239
    base={(g,j):profile(old,g,j) for g in range(10) for j in range(175)}
    result=set()
    for x in data:
        a=effective(x)
        s,k,K,n,E=a
        if 2*s-x[1]<=385 or 2*s-k>385 or abs(n)<=8 or s>239 or k>K:
            continue
        assert K<175
        assert all(jg>59 for i,jg,d in differences(a,base))
        result.add((s,*x[8:14]))
    return result


def main():
    assert __debug__
    fees()
    count,data=collect(285)
    assert count==5206 and len(data)==3916
    print('transfers',sorted(transfer385(data)))
    old=[effective(x) for x in data if 366<=2*x[0]-x[1]<=385]
    assert len(old)==132
    print('old',max(s for s,*_ in old),max(K for _,_,K,_,_ in old),max(E for *_,E in old))
    base={(g,j):profile(old,g,j) for g in range(10) for j in range(175)}
    for x in data:
        a=effective(x)
        if 2*x[0]-x[1]>385 and 2*a[0]-a[1]<=385 and abs(x[3])>8:
            diff=differences(a,base)
            print('transfer',a,len(diff),min(diff,default=None),max(diff,default=None))
