from witness import largest
def stay(p,e,t):
    n=p**e
    assert n<10**20
    edge=n+n//p+1
    x=n+t
    i=0
    while x<edge and i<100000:
        x+=x//largest(x)+1
        i+=1
    return i,x,edge,x>=edge
if __name__=='__main__':
    for p,t in [(2,1),(3,2),(5,2)]:
        for e in range(2,32,4):
            if p**e>=10**14:break
            print(p,e,t,*stay(p,e,t),flush=True)
