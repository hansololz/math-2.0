"""Reconstruct every certificate on the 217 positions using just split indices.
Python 3.11+ standard library. Recomputes all constraints, successful masks,
and witnesses independently of the C enumerator. Does not invoke Lean.
"""
from array import array
import argparse,csv,hashlib,re,shutil,time
from pathlib import Path
from render217 import WIN,render

N=217
FIXED=('Kernel218','Connect218','Core217','Catalogue217','Coverage217','Witness217',
       'Extend217','Count217','Classified217','Exact217','Finite217','ViaPrefix')
# In each four-bit slot count undecided cells of the progression ending
# here. At row ends with e >= 14*d no neighboring band can contribute.
MASKS=tuple(sum(1<<(4*t*d) for t in range(15))for d in range(1,16))
KERNEL=sum(v<<(4*N*i)for i,v in enumerate(MASKS))
LOW=sum(1<<(4*(N*(d-1)+e))for d in range(1,16)for e in range(14*d,N))
HIGH=LOW<<3
SMALL=HIGH-LOW
ONE=HIGH+LOW
THROUGH=[0]*N
FORBIDDEN=[[0]*N for _ in range(N)]
for d in range(1,16):
    for e in range(14*d,N):
        for t in range(15):
            THROUGH[e-t*d]|=1<<(4*(N*(d-1)+e)+3)
for d in range(1,109):
    for a in range(N-2*d):
        x,y,z=a,a+d,a+2*d
        for u,v,w in ((x,y,z),(x,z,y),(y,z,x)):
            FORBIDDEN[u][v]|=1<<(4*w)
            FORBIDDEN[v][u]|=1<<(4*w)
assert LOW.bit_count()==1575

def sha(data):
    return hashlib.sha256(data).hexdigest()

def replay(red,blue,splits,expected_nodes):
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    assert 0<expected_nodes<=90000000 and len(splits)<18000000
    assert max(splits,default=0)<N
    assert len(set(red+blue))==len(red)+len(blue)
    assert all(0<=x<N for x in red+blue)
    pos=deepest=0
    tokens=array('I')
    ends=array('I')
    wins={}
    def mark(free,rows,reds,p):
        banned=1<<(4*p)
        assert free&banned
        forbidden=FORBIDDEN[p]
        for r in reds:banned|=forbidden[r]
        return free&~banned,rows&~THROUGH[p],reds+(p,)
    def walk(free,rows,reds,depth):
        nonlocal pos,deepest
        i=len(tokens)
        assert i<expected_nodes and depth<96
        if depth>deepest:deepest=depth
        counts=free*KERNEL
        available=rows & ~counts
        bottom=counts & SMALL
        empty=(HIGH-bottom)&available
        mask=empty or ((ONE-bottom)&available)
        ends.append(0)
        if mask:
            # Choose the largest difference and then the largest endpoint.
            j,e=divmod((mask.bit_length()-1)//4,N)
            d=j+1
            a=e-14*d
            assert a>=0 and d<=15
            hits=free&(MASKS[j]<<(4*a))
            if empty:
                assert not hits
                tokens.append((a<<12)|(d<<8)|255)
            else:
                assert hits.bit_count()==1
                p=(hits.bit_length()-1)//4
                tokens.append((a<<12)|(d<<8)|p)
                walk(*mark(free,rows,reds,p),depth+1)
        elif free:
            assert pos<len(splits)
            p=splits[pos]
            pos+=1
            tokens.append(p)
            walk(*mark(free,rows,reds,p),depth+1)
            walk(free^(1<<(4*p)),rows,reds,depth+1)
        else:
            assert not rows
            tokens.append(WIN)
            wins[i]=hex(sum(1<<p for p in reds))
        ends[i]=len(tokens)
    state=(sum(1<<(4*i) for i in range(N) if i not in blue),HIGH,())
    for x in sorted(red):state=mark(*state,x)
    walk(*state,0)
    assert pos==len(splits)
    assert len(tokens)==len(ends)==ends[0]==expected_nodes
    return tokens,ends,wins,deepest

def rows(f):
    with f.open('r',encoding='utf8',newline='')as r:return list(csv.DictReader(r,delimiter='\t'))

def one_case(root,r,save):
    key=r['case']
    assert re.fullmatch(r'D[01]{1,4}|E[01]{5}',key)
    red=[int(v)for v in r['red'].split()]
    blue=[int(v)for v in r['blue'].split()]
    splits=(root/(key+'.splits')).read_bytes()
    assert sha(splits)==r['SHA256']and len(splits)+1==int(r['conflicts'])+int(r['wins'])
    assert 2*len(splits)+1+int(r['units'])==int(r['nodes'])
    tok,ends,wins,depth=replay(red,blue,splits,int(r['nodes']))
    assert depth==int(r['depth']) and len(wins)==int(r['wins'])
    assert list(wins.values())==r['masks'].split()
    stats=render(key,red,blue,tok,ends,wins,save)
    assert len(stats['records'])==int(r['pieces'])
    return int(r['conflicts']),len(wins)

def restore(root,dest):
    assert not dest.exists(),'Choose a new output directory'
    dest.mkdir(parents=True)
    manifest=rows(root/'sources.tsv')
    wanted={r['module']:r for r in manifest}
    assert len(wanted)==len(manifest)==1051
    def save(name,text):
        row=wanted.pop(name)
        assert len(text)==int(row['bytes'])and sha(text)==row['SHA256'],name
        with (dest/(name+'.lean')).open('xb')as f:f.write(text)
    for name in FIXED:save(name,(root/(name+'.lean')).read_bytes())
    failures=found=0
    cases=rows(root/'cases.tsv')
    assert len(cases)==24
    for i,r in enumerate(cases,1):
        t=time.monotonic()
        a,b=one_case(root,r,save)
        failures+=a
        found+=b
        print(f"{i}/24 {r['case']}, {time.monotonic()-t:.1f}s, {a:,} conflicts, {b} representatives",flush=True)
    assert (failures,found)==(62704211,1) and not wanted
    for name in ('sources.tsv','cases.tsv','verify217.py','NOTICE','LICENSE','README.md'):
        shutil.copyfile(root/name,dest/name)
    print('Restored 1051 matching Lean source files. Run verify217.py --compile to check them.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without -O')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path)
    restore(Path(__file__).resolve().parent,parser.parse_args().destination)
