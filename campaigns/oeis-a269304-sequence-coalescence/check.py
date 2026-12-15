from array import array
from time import perf_counter
def sieve(N):
    P=array('I',[0])*(N+1)
    P[1]=1
    for p in range(2,N+1):
        if not P[p]:
            P[p:N+1:p]=array('I',[p])*(N//p)
    return P
def test(N):
    start=perf_counter()
    P=sieve(N)
    def f(n):return n+n//P[n]+1
    assert [f(i) for i in range(1,11)]==[3,4,5,7,7,9,9,13,13,13]
    steps=array('I',[0])*(N+1)
    x=1
    anchor=[]
    while x<=N:
        steps[x]=1
        anchor.append(x)
        x=f(x)
    for i in range(N,0,-1):
        if not steps[i]:
            j=f(i)
            if j<=N and steps[j]:steps[i]=steps[j]+1
    assert list(steps[1:13])==[1,3,1,2,1,2,1,2,1,2,2,3]
    assert steps[314]==10 and steps[97]==2 and f(97)==99,(steps[314],steps[97])
    bad=steps.index(0,1)
    print('sieve',N,'first unresolved',bad,'last anchor',anchor[-1],len(anchor),flush=True)
    rec=0
    for n in range(1,bad):
        if steps[n]>rec:
            rec=steps[n]
            x=n
            for i in range(rec-1):x=f(x)
            print(n,rec-1,x,flush=True)
    print('seconds',perf_counter()-start)
if __name__=='__main__':test(10**7)

