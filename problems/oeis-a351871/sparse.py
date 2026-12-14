from itertools import combinations
def majorant(p,S):
    a,b,c,d,e,f,Q=1,0,0,1,0,0,1
    for i in range(p):
        if i in S:g,k=1,1
        elif (i+1)%p in S and (i+2)%p in S:g,k=2,3
        else:g,k=3,3
        a,b,c,d,e,f,Q=c*g,d*g,a+c,b+d,f*g,e+f+Q*g*k,Q*g
    det=(Q-a)*(Q-d)-b*c
    if a>=Q or det<=0:return None
    return ((Q-d)*e+b*f)//det
if __name__=='__main__':
    for p in range(7,17):
        for s in range(1,p):
            L=[majorant(p,S) for S in combinations(range(p),s)]
            if None in L:break
            print(p,s,max(L))
