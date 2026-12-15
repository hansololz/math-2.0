"""Validate exact first entrance times for the completed grid.
Same traversal as grid_audit, but stop at any point on the target cycles."""
from array import array
from math import gcd

def run():
    n=4096
    targets=[(17,42),(21,54),(27,32),(50,57),(27,60),(268,924),(613,2954)]
    periods=[2901,155,3,9,3,12,29]
    expected=[11223673,1233776,62038,4941,58041,396,47]
    # Index by second argument. Low 3 bits give the target label plus one.
    cache=array('I',[0])*(n*n)
    on_cycle={}
    for i,(a,b) in enumerate(targets):
        x,y=a,b
        for j in range(periods[i]):
            assert (x,y) not in on_cycle
            on_cycle[x,y]=i+1
            d=gcd(x,y)
            x,y=y,d+x//d+y//d
            assert ((x,y)==(a,b))==(j+1==periods[i])
    for (x,y),tag in on_cycle.items():
        if x<=n and y<=n:cache[(y-1)*n+x-1]=tag
    counts=[0]*7
    maximum=(0,0,0)
    for b in range(n,0,-1):
        for a in range(n,0,-1):
            if a&b&1:continue
            x,y=a,b
            elapsed=0
            trail=[]
            while True:
                if max(x,y)<=n:
                    key=(y-1)*n+x-1
                    entry=cache[key]
                    if entry:break
                    trail.append((key,elapsed))
                elif (x,y) in on_cycle:
                    entry=on_cycle[x,y]
                    break
                d=gcd(x,y)
                x,y=y,d+x//d+y//d
                elapsed+=1
                assert elapsed<200000
            label=entry&7
            elapsed+=entry>>3
            for key,j in trail:cache[key]=((elapsed-j)<<3)|label
            counts[label-1]+=1
            if elapsed>maximum[0]:maximum=elapsed,a,b
        if b%512==1:print('through descending row',b,counts,maximum,flush=True)
    assert counts==expected
    steps,x,y=maximum
    for j in range(steps):
        assert (x,y) not in on_cycle
        d=gcd(x,y)
        x,y=y,d+(x+y)//d
    assert (x,y) in on_cycle
    from period_audit import audit
    audit(maximum[1:])
    print('verified',sum(counts),'max exact transient',maximum,'target',x,y)
if __name__=='__main__':run()
