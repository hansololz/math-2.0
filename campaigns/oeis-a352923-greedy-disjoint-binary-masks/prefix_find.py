"""Float proposals only. Every row is checked independently by prefix_check.py."""
from math import sqrt, log2, ceil
from pathlib import Path
from sys import argv

def growth(x,R):
    L=1+1/x
    z=2*R**2-1-R
    return min((v,k) for k,v in enumerate([
        L,
        (sqrt(1+R*(L+1)*(L+2))-1)/R,
        (sqrt((1-2*R)**2+4*R*(L*L-1))+2*R-1)/(2*R),
        (sqrt(z*z+4*R*R*((L-1)*(L+2)+R*(L+1)))+z)/(2*R**2)]))

def main(T):
    Q=1<<48
    a=b=0
    counts=[0]*4
    proposals=[]
    for i in range(1,T+1):
        x=i*i/(2*T*T)
        h=-x*log2(x)-(1-x)*log2(1-x)
        R=2**(b/a) if a else 1.
        for j in range(10):
            g,k=growth(x,R)
            A=int((Q+b-a*h)/(log2(g)-h)-Q*5e-11)
            if A<=a:break
            B=b+ceil((A-a)*(h+1e-13))+2
            R=2**(B/A)
        if A<=a:continue
        while True:
            B=b+ceil((A-a)*(h+1e-13))+2
            R=2**(B/A)
            g,k=growth(x,R)
            if (Q+B)/A>log2(g)+1e-12:break
            A-=int(Q*1e-10)
        if A<=a:continue
        a,b=A,B
        counts[k]+=1
        proposals.append((i,A,B,k))
    out=Path(__file__).with_name('prefix.txt')
    out.write_text(str(T)+' '+str(Q)+'\n'+''.join('%d %d %d %d\n'%p for p in proposals),encoding='ascii')
    print('proposed',T,len(proposals),counts,a,b,(a-b)/Q)
if __name__=='__main__':main(int(argv[1]))
