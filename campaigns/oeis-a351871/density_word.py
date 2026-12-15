def evolve(n,r):
    D={4:[(1.,1.,"")]}
    for i in range(1,n+1):
        S=[[] for _ in range(8)]
        for gap,L in D.items():
            for x,y,w in L:
                if gap==7:
                    S[6].append((x/r,x/r,w+"E"))
                    continue
                if gap>=5:
                    S[gap-1].append((y*r*r,(x+y)*r*r,w+"A"))
                    continue
                j=min(4,gap+1)
                S[j].append((y*r*r,(x+y)*r*r,w+"A"))
                S[j].append((y/r,(x+y)/(5*r),w+"5"))
                if gap not in [1,3]:
                    S[0].append((y/r,(x+y)/(3*r),w+"3"))
                # ratio and equality
                t=min(x,y/3)/r
                S[j].append((3*t,t,w+"1"))
                t=min(x/2,y)/r
                S[7].append((t,t,w+"H"))
                t=min(x/3,y)/r
                S[5].append((t,t,w+"X"))
        for j,L in enumerate(S):
            D[j]=[]
            best=0
            for x,y,w in sorted(L,reverse=True):
                if y>best:
                    D[j].append((x,y,w))
                    best=y
        mx=max(max(z[:2]) for L in D.values() for z in L)
        if i==100:print(max((max(x,y),w) for L in D.values() for x,y,w in L))
        if mx<1:print(i,mx);return
if __name__=='__main__':evolve(500,.768)

