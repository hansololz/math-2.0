"""Independent exact replay. Read branching hints from the Lean source itself."""
from pathlib import Path
import re,sys,time
from generate import inputs,home
N=218
# 15 successive blocks of N nibbles. Count possible hits of every blue clause.
masks=[sum(1<<(4*t*d) for t in range(15)) for d in range(1,16)]
kernel=sum(mask<<(4*N*j) for j,mask in enumerate(masks))
low=sum(1<<(4*(j*N+e)) for j in range(15) for e in range(14*(j+1),N))
high=low<<3
assert low.bit_count()==1590
# Only test rows with no red. Separate bit sets for candidate count and covered.
through=[0]*N
for j in range(15):
    d=j+1
    for e in range(14*d,N):
        for t in range(15):through[e-t*d]|=1<<(4*(j*N+e)+3)
forbidden=[[0]*N for _ in range(N)]
for d in range(1,109):
    for a in range(N-2*d):
        x,y,z=a,a+d,a+2*d
        for u,v,w in [(x,y,z),(x,z,y),(y,z,x)]:
            forbidden[u][v]|=1<<(4*w)
            forbidden[v][u]|=1<<(4*w)
def get_tree(source):
    chunks={}
    tok=re.compile(r'branch (\d+)|checkBlock 0x([0-9a-f]+)(?=[ )])|chunk(\d+)')
    packed='private def hintTable' in source
    ranked='private def rankedPoint' in source
    central='let throughOdd' in source
    if packed:
        table=int(re.search(r'hintTable : Nat := (0x\w+)',source)[1],16)
        mask=int(re.search(r'Nat.mul 12 \(Nat.land i (\d+)\)',source)[1])
    for index,line in re.findall(r'private theorem chunk(\d+) : Closed [^\n]+ :=\n  (.*)',source):
        code=[]
        for p,block,num in tok.findall(line):
            if p:code.append(int(p))
            elif num:code.extend(chunks.pop(num))
            elif packed:
                word=int(block,16)
                while word!=1:
                    hint=(table>>(12*(word&mask)))&4095
                    assert word>1 and (hint>>8)>0
                    code.append((hint&255)+(512 if central else 256 if ranked else 0))
                    word>>=hint>>8
            else:
                assert block.startswith('1')
                code.extend(bytes.fromhex(block[1:])[::-1])
        chunks[index]=code
    assert len(chunks)==1
    return next(iter(chunks.values()))

def verify(red,blue,decisions,trace=None):
    pos=leaves=units=depthmax=0
    def place(s,p):
        free,openrows,rr=s
        assert free & (1<<(p*4)), f'cannot mark {p} red'
        banned=1<<(p*4)
        for q in rr:banned |= forbidden[p][q]
        return (free & ~banned,openrows & ~through[p],rr+(p,))
    def walk(s,depth):
        nonlocal pos,leaves,units,depthmax
        free,op,rr=s
        assert op, 'avoiding assignment'
        depthmax=max(depthmax,depth)
        counts=free*kernel
        allowed=op & ~counts
        lower=counts & (high-low)
        if (high-lower)&allowed:
            leaves+=1
            return
        one=((high+low)-lower)&allowed
        if one:
            j,e=divmod(((one&-one).bit_length()-1)//4,N)
            candidates=free & (masks[j]<<(4*(e-14*(j+1))))
            assert candidates.bit_count()==1
            units+=1
            walk(place(s,(candidates.bit_length()-1)//4),depth+1)
        else:
            p=decisions[pos];pos+=1
            if p>=512:
                h=p-512
                half=range(108,-1,-1) if h<109 else range(109,218)
                p=[q for q in half if free&(1<<(4*q))][h%109]
            elif p>=256:
                base=p&240
                cells=[q for q in range(base,min(base+16,N)) if free&(1<<(4*q))]
                p=cells[p&15]
            if trace is not None:trace(free,p)
            walk(place(s,p),depth+1)
            walk((free ^ (1<<(4*p)),op,rr),depth+1)
    s=(sum(1<<(4*p) for p in range(N) if p not in blue),high,())
    for p in red:s=place(s,p)
    walk(s,0)
    assert pos==len(decisions) and leaves==pos+1
    return leaves,units,depthmax

if __name__=='__main__':
    assert verify([],range(15),b'')==(1,0,0)
    for arg in sys.argv[1:]:
        i=int(arg)
        j,ns,h,body,pairs,red,blue=inputs(i)
        text=(home/j['proofFile']).read_text('utf8')
        assert 'theorem OMA.solution : '+ns+'.'+h+' :=' in text
        assert text.startswith('import '+j['module']+'\n')
        assert len(text.encode())<=524288
        t=time.monotonic()
        print(i,verify(red,blue,get_tree(text)),time.monotonic()-t,flush=True)
