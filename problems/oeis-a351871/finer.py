# t=x/(x+y) bands
from collections import defaultdict
def explore(n,r):
    bands=[0,.249,.251,.333,.4,.49,.51,.60,.66,.666,.70,.749,.751,.82,1]
    bands=sorted(set([.4999,.5001,.6666,.6667,.375,.384,.383,.625,.615,.652,.647,.645,.667,.655,.661,.662,.663,.664,.665,.643,.648,.658,.656,.651,.653,.654,.382,.38]+bands+[i/100 for i in range(1,100)]))
    D={(4,i):[(1.,1.,"")] for i in range(len(bands)-1)}
    for i in range(1,n+1):
        S=defaultdict(list)
        def add(j,x,y,l,h,w):
            for b,(lo,hi) in enumerate(zip(bands,bands[1:])):
                a,c=max(lo,l),min(hi,h)
                if a<=c:
                    S[j,b].append((min(x,y*c/(1-c) if c<1 else x),min(y,x*(1-a)/a if a else y),w))
        for (gap,b),L in D.items():
            l,h=bands[b:b+2]
            for x,y,w in L:
                j=4 if gap==-1 else min(4,gap+1)
                one=lambda t:(1-t)/(2-t)
                add(j,y*r*r,(x+y)*r*r,one(h)-1e-6,one(l),w+'A')
                if gap<0:continue
                add(j,y/r,(x+y)/(5*r),5*(1-h)/(1+5*(1-h))-1e-6,1,w+'5')
                if gap not in [1,3]:
                    tri=lambda t:3*(1-t)/(1+3*(1-t))
                    add(0,y/r,(x+y)/(3*r),tri(h)-1e-6,tri(l),w+'3')
                    add(0,y/r,(x+y)/(6*r),6*(1-h)/(1+6*(1-h))-1e-6,1,w+'9')
                if l<=.25<=h:
                    t=min(x,y/3)/r
                    add(j,3*t,t,.74999,.75,w+'R')
                    if gap not in [1,3]:add(0,3*t,t,.74999,.75,w+'R')
                if l<=.75<=h:
                    t=min(x/3,y)/r
                    add(-1,t,t,.49999,.5,w+'X')
                if l<=.5<=h:
                    t=min(x,y)/r
                    add(-2,t,t,.49999,.5,w+'E')
        D={}
        for j,L in S.items():
            D[j]=[]
            best=0
            for x,y,w in sorted(L,reverse=True):
                if y>best:
                    D[j].append((x,y,w))
                    best=y
        mx,ww=max((max(x,y),w) for L in D.values() for x,y,w in L)
        if i%100==0 or mx<1:print(i,mx,ww[-70:],sum(map(len,D.values())),flush=True)
        if mx<1:return
if __name__=='__main__':explore(100,.769)


