"""Read the public report and GitHub numbers as data only. Coordinates are zero based."""
from pathlib import Path
import math, re
home=Path(__file__).resolve().parent
cache=home.parents[1]/'.local'/'lts21'
goals=dict(enumerate([9053512,12622814,17359779,23503546,31347788,41161317],18))
def inverse(n,g):
    assert sorted(g)==list(range(1,n*n+1))
    pos=[0]*len(g)
    for j,a in enumerate(g):
        pos[a-1]=j
    return pos
def grid(n,pos):
    assert sorted(pos)==list(range(n*n))
    g=[0]*len(pos)
    for i,j in enumerate(pos):g[j]=i+1
    return g
def cost(n,g):
    inverse(n,g)
    return sum(math.gcd(a,g[j])*((i//n-j//n)**2+(i%n-j%n)**2)
               for i,a in enumerate(g) for j in range(i))
def archive(n):
    text=' '.join(re.sub(r'<[^>]+>',' ',(cache/'delarchive').read_text('utf8',errors='ignore')).split())
    rows=re.findall(r'\((?:\d+,\s*){'+str(n-1)+r'}\d+\)',text)
    assert len(rows)%n==0
    return [[int(x) for t in rows[j:j+n] for x in re.findall(r'\d+',t)] for j in range(0,len(rows),n)]
def packed(n):
    text=(cache/'delR2').read_text('utf8')
    fields=re.findall(r'exact packed_witness \(by decide\) (\d+) (0x[0-9a-f]+)\s+(0x[0-9a-f]+) (\d+)',text)
    bits,h,inv,_=next(row for row in fields if int(row[-1])==goals[n])
    def split(z):
        b=int(bits)
        return [(int(z,16)>>(b*j))%2**b for j in range(n*n)]
    g=split(h)
    assert inverse(n,g)==split(inv)
    return g
def print_grid(n,g):
    for i in range(n):print(' '.join(f'{a:3d}' for a in g[n*i:n*(i+1)]))
if __name__=='__main__':
    for n,t in goals.items():
        g=packed(n)
        original=archive(n)
        print(n,cost(n,g),[cost(n,a) for a in original if cost(n,a)<2*t])
        assert cost(n,g)==t and g in original
