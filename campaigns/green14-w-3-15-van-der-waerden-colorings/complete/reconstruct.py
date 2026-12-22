"""Expand a compact W(3,15) archive into Lean sources. Python 3.11+ standard library.

There is one byte per split. The input specifies neither the forced positions
nor the contradictions. Those are recomputed here and checked again in Lean.
Comparisons against sources.tsv ensure byte identity with the original sources.
This program runs no compiler. It accepts no unchecked proof imports.
"""
import argparse
from array import array
import csv
import hashlib
from pathlib import Path
import re
import shutil
import time

N=218
FIXED=('Kernel218','Controls218','Cover218','Connect218','GreenFourteen')
# Fifteen bands of 218 4-bit counters. The product with free counts available
# cells by (difference, final point). At actual row ends, exactly the 15
# corresponding positions are aligned. Red hits are tracked separately.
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
assert LOW.bit_count()==1590

def sha(data):
    return hashlib.sha256(data).hexdigest()

def replay(red,blue,splits,expected_nodes):
    """Refuse illegal splits. Recover a start and a difference for every pruning."""
    if not __debug__:raise RuntimeError('Use Python without -O for these checks.')
    assert 0<expected_nodes<=100000000 and len(splits)<20000000
    assert max(splits,default=0)<N
    assert len(set(red+blue))==len(red)+len(blue)
    assert all(0<=x<N for x in red+blue)
    free=sum(1<<(4*x)for x in range(N)if x not in blue)
    pos=0
    deepest=0
    tokens=array('I')
    ends=array('I')
    def mark(free,rows,reds,p):
        banned=1<<(4*p)
        assert free&banned
        forbidden=FORBIDDEN[p]
        for r in reds:banned|=forbidden[r]
        return free&~banned,rows&~THROUGH[p],reds+(p,)
    def walk(free,rows,reds,depth):
        nonlocal pos,deepest
        i=len(tokens)
        assert i<expected_nodes and rows and depth<96
        if depth>deepest:deepest=depth
        counts=free*KERNEL
        available=rows & ~counts
        bottom=counts & SMALL
        empty=(HIGH-bottom)&available
        mask=empty or ((ONE-bottom)&available)
        ends.append(0)
        if mask:
            j,e=divmod(((mask&-mask).bit_length()-1)//4,N)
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
        else:
            assert pos<len(splits)
            p=splits[pos]
            pos+=1
            tokens.append(p)
            walk(*mark(free,rows,reds,p),depth+1)
            walk(free^(1<<(4*p)),rows,reds,depth+1)
        ends[i]=len(tokens)
    state=(free,HIGH,())
    for x in sorted(red):state=mark(*state,x)
    walk(*state,0)
    assert pos==len(splits)
    assert len(tokens)==len(ends)==ends[0]==expected_nodes
    return tokens,ends,deepest

def initial(red,blue):
    mask=(1<<N)-1-sum(1<<q for q in blue)
    st=f'(⟨{hex(mask)},0,0,0,0⟩ : State)'
    for q in sorted(red):st=f'(choose {st} {q})'
    return st

def expand(key,red,blue,tok,ends,save):
    """Emit a uniquely numbered family of pieces, and a theorem joining them."""
    assert re.fullmatch(r'(?:L[01]{0,3}|T[01]{4})',key)
    names=[]
    def term(i,s,child):
        p=tok[i]&255
        assert p<218
        left=child(i+1,f'(choose {s} {p})')
        if tok[i]>255:
            assert ends[i+1]==ends[i]
            right=f'(block 0x1{tok[i]:05x} (by decide +kernel))'
        else:
            j=ends[i+1]
            assert ends[j]==ends[i]
            right=child(j,f'(erase {s} {p})')
        return f'(fork {p} {left} {right})'
    def small(i,s):
        if ends[i]-i>1360:return term(i,s,small)
        word=''.join(f'{x:05x}' if x>255 else f'{x:03x}'for x in reversed(tok[i:ends[i]]))
        return '(block 0x1'+word+' (by decide +kernel))'
    def piece(i,s):
        name='P'+key+'N'+str(len(names))
        code=['import Kernel218\n\nnamespace W218.'+name+'\n\n']
        def mid(k,state):
            if ends[k]-k>29000:return term(k,state,mid)
            label='c'+str(len(code))
            code.append(f'set_option maxHeartbeats 80000000 in\ntheorem {label} : Closed {state} :=\n  '+small(k,state)+'\n\n')
            return label
        end=mid(i,s)
        code.append(f'set_option maxHeartbeats 80000000 in\ntheorem done : Closed {s} :=\n  {end}\n\n')
        code.append(f'#print done\n#print axioms done\nend W218.{name}\n')
        save(name,''.join(code).encode('utf8'))
        names.append(name)
        return name+'.done'
    def top(i,s):
        return term(i,s,top)if ends[i]-i>600000 else piece(i,s)
    start=initial(red,blue)
    joined=top(0,start)
    main='C'+key
    code=''.join('import '+name+'\n'for name in names)
    code+=f'\nnamespace W218\nset_option maxHeartbeats 80000000 in\ntheorem {main} : Closed {start} :=\n  {joined}\n\n#print {main}\n#print axioms {main}\nend W218\n'
    save(main,code.encode('utf8'))
    return len(names)

def rows(f):
    with f.open('r',encoding='utf8',newline='')as r:return list(csv.DictReader(r,delimiter='\t'))

def one_case(root,r,save):
    key=r['case']
    assert re.fullmatch(r'(?:L[01]{0,3}|T[01]{4})',key)
    red=[int(v)for v in r['red'].split()]
    blue=[int(v)for v in r['blue'].split()]
    splits=(root/(key+'.splits')).read_bytes()
    assert sha(splits)==r['SHA256']and len(splits)+1==int(r['leaves'])
    tok,ends,depth=replay(red,blue,splits,int(r['nodes']))
    assert depth==int(r['depth'])
    count=expand(key,red,blue,tok,ends,save)
    assert count==int(r['pieces'])
    return len(splits)+1

def restore(root,dest):
    assert not dest.exists(),'Use a fresh directory.'
    dest.mkdir(parents=True)
    manifest=rows(root/'sources.tsv')
    wanted={r['module']:r for r in manifest}
    assert len(wanted)==len(manifest)==976
    def save(name,text):
        row=wanted.pop(name)
        assert len(text)==int(row['bytes'])and sha(text)==row['SHA256'],name
        with (dest/(name+'.lean')).open('xb')as f:f.write(text)
    for name in FIXED:
        save(name,(root/(name+'.lean')).read_bytes())
    total=0
    cases=rows(root/'seeds.tsv')
    assert len(cases)==19
    for i,r in enumerate(cases,1):
        t=time.monotonic()
        total+=one_case(root,r,save)
        print(f"{i}/19 {r['case']}, {time.monotonic()-t:.1f} s, cumulative {total:,} terminals",flush=True)
    assert total==64111252 and not wanted
    for name in ('sources.tsv','cases.tsv','verify_sources.py','NOTICE','LICENSE','README.md'):
        shutil.copyfile(root/name,dest/name)
    print('Restored 976 matching Lean source files. Run verify_sources.py --compile to check the proof.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without -O for these checks.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path)
    restore(Path(__file__).resolve().parent,parser.parse_args().destination)
