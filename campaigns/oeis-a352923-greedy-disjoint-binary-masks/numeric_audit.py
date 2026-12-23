"""Bound the ordinary magnitude of the neighbours of a word of given weight.
Audit all records found in the smaller independent scan and the saved prefix.
"""
from pathlib import Path
from sparse_audit import read
from audit import profiles
from escapes import data
import sys

def main(report,pairs,common):
    t,multiples,*_=profiles("b")
    lines=Path(__file__).with_name(report).read_text(encoding="utf16").splitlines()
    n=0;answers={}
    for line in lines:
        if line.startswith('width '):
            w,s,m,p=map(int,line.split()[1:])
            assert w==n+1 and (s,m,p)==(t[w]['s'],t[w]['m'],t[w]['p'])
            n=w
        if line.startswith('min '):
            k,y,K,i,z,H,j=map(int,line.split()[1:])
            assert K.bit_count()==H.bit_count()==k and y&K==z&H==0
            assert k not in answers
            answers[k]=(y,K,i,z,H,j)
    assert n>=common and all(k in answers for k in range(1,n+1))
    D=read(pairs,common)
    assert D==read('sparse-m29.txt',common)==read('sparse-b29.txt',common)
    print('common rows',len(D),'completed n',n)
    # A successor neighbour y at or below s_n has its centre before it.
    # A predecessor neighbour before s_n has its centre at or before s_n.
    # y=M_n can be followed by an unrecorded centre, so on the left
    # use the strict cutoff M_n.
    f=data(22)
    cap=1<<n
    if n==29 and common==29:
        # Every smaller nonnegative number than the low destination at
        # this multiple was compatible and had to occur strictly earlier.
        # A later sparse record ensures both adjacent centres were scanned.
        i,remaining,b,c=multiples[30][30]
        key=30<<30
        assert 0<c<1<<30 and remaining>0 and not ((c|b)&key) and i>t[29]['s']
        with Path(__file__).with_name(pairs).open(encoding='utf-8-sig') as src:
            matches=[tuple(map(int,line.split())) for line in src
                     if not line.startswith('width ') and int(line.split()[0])>=i]
        assert matches[0]==(i,b,key,c) and matches[-1][0]>i
        print('low cutoff from row 30 at',i,'is',c,'later record',matches[-1][0])
        cap=max(cap,c)
    gpu={int(x[1]):tuple(map(int,x[2:])) for x in (
         line.split() for line in Path(__file__).with_name('numeric-gpu.txt').read_text(encoding='utf16').splitlines())
         if x and x[0]=='min'}
    for k,(y,K,i,z,H,j) in answers.items():
        if K<len(f):assert f[K]==y
        if z<len(f):assert f[z]==H
        if k<=25 and K<len(f):assert gpu[k][:2]==(y,K)
        if k<=22:assert gpu[k][3:5]==(z,H)
        if i+1<=t[common]['s'] and y.bit_count()<=4:
            assert D[y][:2]==(i+1,K)
        if j-1<=t[common]['s'] and z.bit_count()<=4:
            assert D[z][::2]==(j-1,H)
        lower1,lower2=min(y,cap),min(z,cap-1)
        print(k,'right',lower1,'left',lower2,'conditions',lower1>=k<<k,lower2>=max(0,k-1)<<k)
        if k<<k<=cap: assert lower1>=k<<k
        if (k-1)<<k<cap: assert lower2>=(k-1)<<k
    # Verify the two minima independently through the first 2^18
    # central inputs for small weights, using only seen low successors.
    for k in range(1,min(13,n)+1):
        high=min(1<<18,len(f))
        assert min((f[a],a) for a in range(1,high) if a.bit_count()==k)==answers[k][:2]
        assert min((a,f[a]) for a in range(high) if f[a].bit_count()==k)==answers[k][3:5]
    print('independent small minima agree through',min(13,n))

if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]))
