from math import gcd
def check(x,y):
    b=max(x,y)<<64
    for t in range(1,201):
        d=gcd(x,y)
        b=b*10**6//594441 if d==1 else b*771//1000
        x,y=y,d+x//d+y//d
        if b>=x<<67 and b>=y<<67:return t
    raise ValueError((x,y))
if __name__=='__main__':
    n=maximum=total=0
    for s in range(2,10000,2):
        for x in range(1,s,2):
            steps=check(x,s-x)
            if steps>maximum:
                maximum=steps
                print('record',x,s-x,steps,flush=True)
            n+=1
            total+=steps
    print(n,maximum,total)
