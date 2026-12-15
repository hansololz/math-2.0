from math import gcd
from time import perf_counter
from collections import Counter
def grid(N,cap):
    stride=N+1
    table=bytearray(stride*stride)
    labels={}
    tally=Counter()
    longest=0
    largest=0
    start=perf_counter()
    for a in range(1,N+1):
        for b in range(1+(a%2),N+1,1+(a%2)):
            x,y=a,b
            seen={}
            assign=[]
            while True:
                if x<=N and y<=N:
                    j=x*stride+y
                    tag=table[j]
                    if tag:break
                    assign.append(j)
                key=(x,y)
                if key in seen:
                    seq=list(seen)[seen[key]:]
                    mark=(len(seq),min(seq))
                    if mark not in labels:
                        labels[mark]=len(labels)+1
                        print('cycle',mark,'from',a,b,'max',max(seq)[0],flush=True)
                    tag=labels[mark]
                    break
                if len(seen)>=cap:raise ArithmeticError((a,b,x,y))
                seen[key]=len(seen)
                largest=max(largest,x,y)
                g=gcd(x,y)
                x,y=y,g+(x+y)//g
            longest=max(longest,len(seen))
            for j in assign:table[j]=tag
            tally[tag]+=1
        if a%128==0 or a==N:print('through',a,'counts',tally,'direct steps max',longest,'peak',largest,'seconds',perf_counter()-start,flush=True)
    assert sum(tally.values())==N*N-((N+1)//2)**2
    print(labels)
if __name__=='__main__':grid(4096,100000)
