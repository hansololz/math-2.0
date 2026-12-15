from filter_rays import *
def pairs(H,P):
    ret=[]
    for a in range(1,H+1,2):
        for b in range(1,H+1,2):
            if gcd(a,b)>1:continue
            for e in edges(a,b,H,P):
                c,d,h,G=e
                if c*d%2==0 or h%2:continue
                if ok(filters(a,b,e)+[(0,2,2)]):ret.append((a,b,e))
    print(len(ret))
    for a,b,e in ret:
        c,d,h,G=e
        if c*d>=a*b:print(a,b,c,d,h,G)
if __name__=='__main__':pairs(51,18)
