"""Dynamic programming for hint cost versus the number of checked states."""
from pathlib import Path
import sys,hashlib
from mirror import work
from array import array
def profile(key):
    data=((work/(key+'.bin')) if key.startswith('x') else work.parent/f'case{key}.bin').read_bytes()
    m=memoryview((work/(key+'.nodes')).read_bytes()).cast('i')
    costs=memoryview((work/(key+'.costs')).read_bytes()).cast('Q')
    n=len(m)//3
    assert len(costs)==len(m)==n*3 and n==data.count(255)-1 and m[2]==n
    left=array('i',[-1])*n
    right=array('i',[-1])*n
    toll=array('i',[0])*n
    for i in range(n):
        at,end,hi=m[3*i:3*i+3]
        assert data[at]<218 and i<hi<=n
        t=end-at
        k=at+1
        j=i+1
        for which in (left,right):
            while data[k]==254:k+=1
            if data[k]==255:k+=1
            else:
                assert m[3*j]==k
                which[i]=j
                t-=m[3*j+1]-k
                k=m[3*j+1]
                j=m[3*j+2]
        assert k==end and j==hi
        toll[i]=t
    return data,m,costs,n,left,right,toll

def optimise(stats,modes,penalty,raw=5.5):
    data,m,costs,n,left,right,toll=stats
    markbits=1 if len(modes)==1 else 2 if len(modes)==2 else 3
    nodes=[0]*(n+1)
    bits=[0.]*(n+1)
    choices=bytearray(n)
    for i in range(n-1,-1,-1):
        l,r=left[i],right[i]
        nc=toll[i]+nodes[l]+nodes[r]
        b=raw+1+bits[l]+bits[r]
        for mode in modes:
            c=costs[3*i+mode]
            if not c:continue
            z=(c&65535)*2-1+((c>>16)&65535)
            if z*penalty+markbits < nc*penalty+b:
                nc=z;b=markbits;choices[i]=mode+1
        nodes[i]=nc;bits[i]=b
    return bits[0]/n,(nodes[0]+m[0])/len(data),choices

if __name__=='__main__':
    stats=profile(sys.argv[1])
    for modes in ([0],[1],[2],[0,1]):
        parts=[]
        for penalty in (0,.18,.5,1,2):
            bits,scale,_=optimise(stats,modes,penalty)
            parts.append(f'{bits:.2f}b {scale:.2f}x')
        print(modes,'   '.join(parts),flush=True)
