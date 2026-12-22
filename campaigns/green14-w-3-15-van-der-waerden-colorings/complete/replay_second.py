"""Independent one-core replay of the actual compressed follow-up Lean sources.
No local search logs or per-node GPU data are needed. The interpreter recovers
its branch decisions from the nested Lean proof applications and numerals.
"""
import json,re,time,sys
from reconstruct import N,HIGH,LOW,SMALL,ONE,KERNEL,MASKS,FORBIDDEN,THROUGH
from second import work,stage,inputs,gate,stamp,digest,write
from gen_second import codes
from batch import deadline
TWO=HIGH+2*LOW
def parse(code):
    built={}
    def expr(matches):
        p,x,k=next(matches)
        if x:return int(x,16)
        if k:return built.pop('c'+k)
        return int(p),expr(matches),expr(matches)
    for name,term in re.findall(r'^private theorem (c\d+|done) : Closed [^\n]+ :=\n  (.*)$',code,re.M):
        it=iter(re.findall(r'\bfork (\d+)|\bblock 0x([0-9a-f]+)|\bc(\d+)\b',term))
        assert name not in built
        built[name]=expr(it)
        assert next(it,None)is None
    assert list(built)==['done']
    return built['done']
def place(free,rows,red,p):
    bit=1<<(p*4)
    assert 0<=p<N and free&bit
    ban=bit
    table=FORBIDDEN[p]
    for q in red:ban|=table[q]
    return free&~ban,rows&~THROUGH[p],red+(p,)

def count_tree(red,blue,root,table,mask):
    leaves=units=deepest=auto=explicit=cuts=forks=forced_forks=0
    def walk(free,rows,rr,word,fuel,level):
        nonlocal leaves,units,deepest,auto,explicit,cuts,forks,forced_forks
        if level>deepest:deepest=level
        assert rows
        if type(word) is tuple:
            p,l,r=word
            # The generator turns a singleton above a proof block into an
            # explicit fork. Its blue child is an extra immediate conflict.
            evidence=free*KERNEL
            possible=rows&~evidence
            assert not ((HIGH-(evidence&SMALL))&possible)
            single=(ONE-(evidence&SMALL))&possible
            if single:
                j,e=divmod(((single&-single).bit_length()-1)//4,N)
                assert free&(MASKS[j]<<(4*(e-14*(j+1))))==1<<(4*p)
                assert r==1
                forced_forks+=1
            forks+=1
            assert walk(*place(free,rows,rr,p),l,96,level+1)==1
            assert walk(free^(1<<(4*p)),rows,rr,r,96,level+1)==1
            return 1
        assert fuel and word
        cnt=free*KERNEL
        avail=rows&~cnt
        bottom=cnt&SMALL
        if (HIGH-bottom)&avail:
            leaves+=1
            return word
        single=(ONE-bottom)&avail
        if single:
            j,e=divmod(((single&-single).bit_length()-1)//4,N)
            rem=free&(MASKS[j]<<(4*(e-14*(j+1))))
            assert rem.bit_count()==1
            units+=1
            return walk(*place(free,rows,rr,(rem.bit_length()-1)//4),word,fuel-1,level+1)
        if word%2==0:
            cuts+=1
            assert walk(free,rows,rr,1,fuel-1,level)==1
            return word>>1
        if word==1:
            pairs=(TWO-bottom)&avail
            assert pairs
            j,e=divmod(((pairs&-pairs).bit_length()-1)//4,N)
            rem=free&(MASKS[j]<<(4*(e-14*(j+1))))
            assert rem.bit_count()==2
            p=(rem.bit_length()-1)//4
            auto+=1
        else:
            word>>=1
            ix=word&mask
            h,n=table[ix]
            assert n>0
            word>>=n
            assert word
            # Select by rank in the chosen half, starting at the center.
            half=range(108,-1,-1) if h<109 else range(109,218)
            rank=h%109
            for p in half:
                if free&(1<<(4*p)):
                    if not rank:break
                    rank-=1
            else:raise ValueError('hint out of range')
            explicit+=1
        tail=walk(*place(free,rows,rr,p),word,fuel-1,level+1)
        return walk(free^(1<<(4*p)),rows,rr,tail,fuel-1,level+1)
    state=(sum(1<<(4*i)for i in range(N) if i not in blue),HIGH,())
    for p in sorted(red):state=place(*state,p)
    assert walk(*state,root,96,0)==1
    assert leaves==1+forks+auto+explicit
    return dict(leaves=leaves,units=units,auto=auto,explicit=explicit,cuts=cuts,forks=forks,forced_forks=forced_forks,depth=deepest)

def run(key):
    child=json.loads((stage/('group'+key[:3]+'.json')).read_bytes())[int(key[-1])-1]
    f=stage/'proofs'/(child['id']+'.lean')
    out=stage/'replay2'/(key+'.json')
    if out.exists():
        j=json.loads(out.read_bytes())
        assert j['sha']==digest(f) and j['checker']==digest(work_script)
        return j
    txt=f.read_text('utf8')
    hint=int(re.search(r'private def hintTable : Nat := (0x[0-9a-f]+)',txt)[1],16)
    mask=int(re.search(r'Nat.mul 12 \(Nat.land i (\d+)\)',txt)[1])
    assert 0<mask<=1023 and mask&(mask+1)==0
    table=[((hint>>(12*i))&255,(hint>>(12*i+8))&15) for i in range(mask+1)]
    assert 'readPoint (Nat.xor free (firstBit free))'in txt
    assert 'let throughOdd' in txt
    parts=child['paths']
    assert len(parts)==len(re.findall(r'^namespace S\d+$',txt,re.M))
    t=time.monotonic()
    results={}
    for i,k in enumerate(parts):
        assert time.time()<deadline-1200
        section=txt.split(f'\nnamespace S{i}\n')[1].split(f'\nend S{i}\n')[0]
        j,ns,h,body,pairs,red,blue=inputs(int(k))
        blank=int(re.search(r'private def blankMask : Nat := (0x[\da-f]+)',section)[1],16)
        start=re.search(r'private def start : State := (.+)',section)[1]
        assert list(map(int,re.findall(r' (\d+)\)',start)))==sorted(red)
        assert blank==sum(1<<(5*q)for q in range(N)if q not in blue)
        results[k]=count_tree(red,blue,parse(section),table,mask)
    r=dict(key=key,id=child['id'],sha=digest(f),checker=digest(work_script),parts=results,seconds=round(time.monotonic()-t,3))
    write(out,json.dumps(r,indent=1,sort_keys=True)+'\n')
    return r

work_script=__import__('pathlib').Path(__file__).resolve()

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    try:
        keys=sys.argv[1:]or[c+str(i+1)for c in codes for i,_ in enumerate(json.loads((stage/('group'+c+'.json')).read_bytes()))]
        for idx,k in enumerate(keys):
            if idx%4==0:stamp(f'Replay follow-up {k}, {gate(2)}.')
            d=run(k)
            stamp(f'Independent replay {k}, {sum(x["leaves"] for x in d["parts"].values())} leaves, {d["seconds"]}s.')
    except Exception as exc:
        stamp('Independent replay interruption '+str(exc)[:184])
        raise
