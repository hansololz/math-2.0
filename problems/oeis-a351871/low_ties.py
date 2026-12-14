from low import block
from low_audit import check
for m in range(771,10000,1542):
    for j in range(1,min(m+1,10000-m),2):
        for x,y in [(m,j),(j,m)]:
            a,b=block(x,y,8,121),check(x,y)
            if a!=b:print(x,y,a,b,b-a)
