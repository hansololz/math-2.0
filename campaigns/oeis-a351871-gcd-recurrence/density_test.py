def evolve(n,r):
    D={4:[(1.,1.)]}
    for i in range(1,n+1):
        S=[[] for _ in range(7)]
        for gap,L in D.items():
            for x,y in L:
                if gap>=5:
                    S[gap-1].append((y*r*r,(x+y)*r*r))
                    continue
                j=min(4,gap+1)
                S[j].append((y*r*r,(x+y)*r*r))
                S[j].append((y/r,(x+y)/(5*r)))
                if gap not in [1,3]:
                    S[0].append((y/r,(x+y)/(3*r)))
                # ratio and equality
                t=min(x,y/3)/r
                S[j].append((3*t,t))
                t=min(x,y)/r
                S[6].append((t,t))
                t=min(x/3,y)/r
                S[5].append((t,t))
        for j,L in enumerate(S):
            D[j]=[]
            best=0
            for x,y in sorted(L,reverse=True):
                if y>best:
                    D[j].append((x,y))
                    best=y
        mx=max(max(z) for L in D.values() for z in L)
        if i%50==0 or mx<1:print(i,mx,sum(map(len,D.values())))
        if mx<1:return
if __name__=='__main__':evolve(500,.768)

