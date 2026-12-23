"""Build and check the integer certificate for the shrinking-dimension bound.
The default run prints diagnostics only. 'lean' emits a block for Proof.lean.
"""
from functools import lru_cache
import sys

K=8192
L=4096
Q=1<<36


@lru_cache(None)
def lower_log(j):
    assert j>0
    return (j**K).bit_length()-1


def nodes(steps):
    a=b=0
    for h in range(1,steps+1):
        j=h*(L//2)//steps
        l=lower_log(j)
        m=lower_log(L-j)
        u=lower_log(L+j)+1
        # H <= num/(K*L), R <= diff/K in base 2
        num=12*K*L-j*l-(L-j)*m
        diff=u-l
        A=((Q+b)*K*L-a*num)//(diff*L-num)
        if A<=a:continue
        B=b+((A-a)*num+K*L-1)//(K*L)
        yield (j,l,m,u,A,B)
        a,b=A,B


def check(rows):
    a=b=0
    for j,l,m,u,A,B in rows:
        assert j>0 and 2*j<=L and a<=A and A<=1000*B
        assert 2**l<=j**K and 2**m<=(L-j)**K and (L+j)**K<=2**u
        assert A*u<=A*l+(Q+B)*K
        assert (A-a)*12*K*L+b*K*L<=B*K*L+(A-a)*(j*l+(L-j)*m)
        a,b=A,B
    assert 200*a>200*b+71*Q
    assert 800*(200*a-200*b-71*Q)+200*Q>320*a
    return a,b


def cert(n):
    a,b,k,v,r=1,n,1,2,71*n//200-1
    while r>0:
        if 2*k+1>n:return False
        if a+b>=v:
            v=(v*(n+1)+(a+b)*(k+1)-a*(n-k))//(k+1)
            r-=1
        a,b,k=a+b,b*(n-k)//(k+1),k+1
    return 2*v<2**n


def block(rows):
    for i in range(0,len(rows),40):
        group=rows[i:i+40]
        part=',\n    '.join('⟨'+','.join(map(str,row))+'⟩' for row in group)
        yield f'def block{i//40} : List Node :=\n  [ {part} ]'
    a,b=rows[-1][-2:]
    yield ('set_option maxHeartbeats 200000000 in\nset_option maxRecDepth 12000 in\n'
           f'theorem last_line : Valid {a} {b} := by')
    s='  have p0 : Valid 0 0 := @base_line\n'
    for i in range(0,len(rows),40):
        k=i//40
        A,B=rows[min(i+40,len(rows))-1][-2:]
        s+=f'  have p{k+1} : Valid {A} {B} := advance p{k} block{k} (by decide +kernel)\n'
    yield s+f'  exact @p{k+1}'


if __name__=='__main__':
    rows=list(nodes(1200))
    a,b=check(rows)
    if 'lean' in sys.argv:
        print('\n'.join(block(rows)))
    else:
        print('count',len(rows),'first',rows[0],'last',rows[-1])
        print('Q',Q,'coefficient',(a-b)/Q,'intercept loss',1.6*a/Q-1)
        bad=[n for n in range(3,800) if not cert(n)]
        print('finite 3..799, failures',bad)
        assert not bad
