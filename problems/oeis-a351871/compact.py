from array import array
from math import gcd
from time import perf_counter
def prove(H,limit=300):
    start=perf_counter()
    radius=4*H*(H+1)
    print('start',H,radius,flush=True)
    ds=[[] for _ in range(2*H+1)]
    for s in range(2,2*H+1):
        ds[s]=[(g,s//g) for g in range(1,s+1) if s%g==0 and s//g<=H and g%2==s%2]
    rows=[{} for i in range(H+1)]
    for y in range(1,H+1):
        for x in range(1,H+1):
            if gcd(x,y)==1:
                b=radius-(x+y)%2
                rows[y][x]=array('i',[-b,b])
    for i in range(1,limit+1):
        new=[{} for _ in range(H+1)]
        count=states=0
        for y in range(1,H+1):
            tmp={}
            for x,A in rows[y].items():
                s=x+y
                if s%2==0:
                    it=iter(A)
                    for a,b in zip(it,it):
                        if a<=0<=b:
                            tmp.setdefault(1,[]).append((y*s,y*s))
                            break
                for g,z in ds[s]:
                    u=g*y
                    parity=(z+y)&1
                    B=tmp.setdefault(z,[])
                    it=iter(A)
                    for a,b in zip(it,it):
                        # inverse input = g*(u-L'), between a and b
                        lo=u-b//g
                        hi=u+(-a)//g
                        lo+=(lo^parity)&1
                        hi-=(hi^parity)&1
                        if hi<lo:continue
                        if (u^parity)&1 or u<lo or hi<u:
                            B.append((lo,hi))
                        else:
                            if lo<u:B.append((lo,u-2))
                            if hi>u:B.append((u+2,hi))
            rows[y].clear()
            for z,B in tmp.items():
                if not B:continue
                B.sort()
                A=array('i')
                l,r=B[0]
                for a,b in B:
                    if a>r+2:
                        A.append(l);A.append(r)
                        l,r=a,b
                    elif r<b:r=b
                A.append(l);A.append(r)
                new[z][y]=A
                count+=len(A)//2
                states+=1
        rows=new
        if i%5==0:print('step',i,states,count,perf_counter()-start,flush=True)
        if not count:
            print('empty',H,i,perf_counter()-start,flush=True)
            return
    print('remaining',states,count,flush=True)
if __name__=='__main__':
    prove(100)
    prove(600)
