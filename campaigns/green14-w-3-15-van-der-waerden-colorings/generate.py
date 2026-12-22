"""Build local and single-file submission versions of the W(3,15) certificate."""
from check import home, temp, visit
import re, json, hashlib, sys
import collections, heapq

def rank_tape(i,red,blue,splits,central=False):
    """Encode each point by its ordinal in its group of 16 unassigned cells."""
    from replay import verify
    path=temp/f'trace{i}.dat'
    if not path.exists():
        with path.open('wb') as f:
            def trace(free,p):f.write(free.to_bytes(109,'little')+bytes([p]))
            verify(red,blue,splits,trace)
    data=path.read_bytes()
    assert len(data)==110*len(splits) and data[109::110]==splits
    def rank(k,p):
        if central:
            f=int.from_bytes(data[k*110:k*110+109],'little')
            if p<109:return ((f>>(4*(p+1)))&((1<<(4*(108-p)))-1)).bit_count()
            return 109+((f>>(4*109))&((1<<(4*(p-109)))-1)).bit_count()
        off=p&240
        f=int.from_bytes(data[k*110+off//2:k*110+off//2+8],'little')
        return off+(f&((1<<(4*(p-off)))-1)).bit_count()
    return bytes(rank(k,p) for k,p in enumerate(splits))

lanes=sum(1<<(5*j) for j in range(16))
rankDecoder=f"""-- In each group, the low four hint bits select a free cell by rank.
-- Multiplication sums the earlier free positions in five-bit fields.
private def rankedPoint (s : State) (i : Nat) : Nat :=
  let h := hint i
  let base := Nat.land h 240
  let mask := {hex(lanes)}
  let free := Nat.xor s.candidates s.marked
  let cells := Nat.land mask (Nat.shiftRight free (Nat.mul 5 base))
  let before := Nat.land {hex(lanes*15)} (Nat.shiftLeft (Nat.mul cells mask) 5)
  let diff := Nat.xor before (Nat.mul mask (Nat.land h 15))
  let bit := Nat.land (Nat.sub {hex(lanes*16)} diff) (Nat.shiftLeft cells 4)
  Nat.add base (findIndex bit)

"""

pairLanes=sum(1<<(10*j) for j in range(109))
centralDecoder=f"""-- Rank from the center within the chosen half. The ten-bit fields
-- store prefix counts through the even and odd cell of each pair.
private def rankedPoint (s : State) (i : Nat) : Nat :=
  let h := Nat.land (hint i) 255
  let lanes := {hex(pairLanes)}
  let high := Nat.shiftLeft lanes 9
  let free := Nat.xor s.candidates s.marked
  let evens := Nat.land free lanes
  let odds := Nat.land (Nat.shiftRight free 5) lanes
  let throughOdd := Nat.land (Nat.mul (Nat.add evens odds) lanes) (Nat.mul lanes 255)
  let throughEven := Nat.sub throughOdd odds
  let leftCount := Nat.land (Nat.shiftRight throughEven 540) 511
  let rank := if Nat.ble h 108 then Nat.sub leftCount (Nat.add h 1)
    else Nat.add leftCount (Nat.sub h 109)
  let bound := Nat.mul (Nat.add rank 512) lanes
  let hitE := Nat.xor high (Nat.land high (Nat.sub bound throughEven))
  let hitO := Nat.xor high (Nat.land high (Nat.sub bound throughOdd))
  findIndex (firstBit (Nat.lor (Nat.shiftRight hitE 5) hitO))

"""

def pack_codes(splits):
    """Choose a short prefix code from split frequencies. Low bit comes first."""
    counts=collections.Counter(splits)
    floor=1
    while True:
        h=[(max(n,floor),[v]) for v,n in counts.items()]
        heapq.heapify(h)
        book={p:(0,0) for p in counts}
        while len(h)>1:
            a,x=heapq.heappop(h)
            b,y=heapq.heappop(h)
            for bit,pts in enumerate((x,y)):
                for p in pts:
                    n,r=book[p]
                    book[p]=n+1,2*r+bit
            heapq.heappush(h,(a+b,x+y))
        width=max(n for n,r in book.values())
        if width<=10: break
        floor*=2
    size=1<<width
    table=[None]*size
    for p,(n,r) in book.items():
        for j in range(r,size,1<<n):
            assert table[j] is None
            table[j]=p+256*n
    tbl=sum(v<<(12*j) for j,v in enumerate(table))
    def encode(data):
        x=1
        for p in reversed(data):
            n,r=book[p]
            x=(x<<n)+r
        return hex(x)
    return encode, f"""-- Prefix codes reduce the file size. Only the point and next hint depend on them.
private def hintTable : Nat := {hex(tbl)}
private def hint (i : Nat) := Nat.shiftRight hintTable (Nat.mul 12 (Nat.land i {size-1}))
private def nextHint (i : Nat) := Nat.shiftRight i (Nat.land (Nat.shiftRight (hint i) 8) 15)

"""

REF = 'Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4'
REV = '1178e5e7c7fe069c099aca3ef435c07f5315cb32'
url = f'https://github.com/lefttosolve2/open-math-agents/blob/{REV}/proofs/{REF}.lean'

def inputs(i):
    db=json.loads((home/'targets.json').read_text('utf8'))
    if i>=100:
        folder=home/'groups'/str(i//10)
        j=json.loads((folder/'targets.json').read_text('utf8'))[str(i)]
        assert j['origin']=='local split'
    elif str(i) in db:
        j=db[str(i)]
    elif i in (42,43,44,45) and (home/'groups'/str(i)/'parent.json').exists():
        j=json.loads((home/'groups'/str(i)/'parent.json').read_bytes())
        assert j['points']>0
        if (temp/f'api{i}').exists():
            saved=json.loads((temp/f'api{i}').read_bytes())
            assert all(saved[k]==v for k,v in j.items())
    else:
        j=json.loads((temp/f'api{i}').read_text('utf8'))
        assert j['kind']=='step' and j['points']>0 and not j['blocked'] and not j['solved']
    ns='OMA.'+j['module'].split('.')[1]
    h='H'+str(j['k'])
    body=j['statement']
    parent=folder/'reductions'/(j['reduction']+'.lean') if i>=100 else temp/f'par{i}'
    if parent.exists():
        source=parent.read_text('utf8')
        original=source.split('def '+h+' : Prop :=')[1].split('\n\n')[0].strip()
        assert original.split()==body.split() and 'namespace '+ns in source
        body=original
    assert j['id']==j['reduction']+'.'+h
    if j.get('pathBlock'):
        # A disjunction of colorings has no single start mask.
        return j,ns,h,body,None,None,None
    assert re.fullmatch(r'Green14\.W_3_15(\.R\d+\.H\d+)+',j['id'])
    assert j['proofFile']=='proofs/'+j['id']+'.lean'
    assert j['module']=='OMAReductions.R_'+j['reduction'].replace('.','_')
    if i==41:
        assert '∀ c : ℕ → Bool' in body
        pairs=[(int(n),b) for n,b in re.findall(r'c (\d+) = (true|false)',body)]
        assert pairs==[(108,'true'),(121,'true'),(217,'false'),(91,'false'),
                       (93,'false'),(97,'false'),(99,'false'),(101,'true')]
        return j,ns,h,body,pairs,[101,108,121],[91,93,97,99,*range(109,121),217]
    t=body.split('(∀ a d')[0]
    pairs=[(108,'true' if 'r 108 = true' in t else 'false')]
    pairs += [(int(n),b) for n,b in re.findall(r'r \(Fin.ofNat 217 (\d+)\) = (true|false)',t)]
    hi = pairs[1][0]
    assert '108 < i.val → i.val < '+str(hi) in t
    red=sorted(n for n,b in pairs if b=='true')
    blue=sorted([n for n,b in pairs if b=='false']+list(range(109,hi))+[217])
    return j,ns,h,body,pairs,red,blue

def forced_position(red,blue,state):
    """Recover a forced split on a large subtree from the preceding choices."""
    from replay import forbidden,through,high,low,kernel,masks,N
    free=sum(1<<(4*q) for q in range(N) if q not in blue)
    openrows=high
    reds=[]
    def set_red(q):
        nonlocal free,openrows
        assert free & (1<<(4*q))
        for r in reds:free &= ~forbidden[q][r]
        openrows &= ~through[q]
        free &= ~(1<<(4*q))
        reds.append(q)
    for q in red:set_red(q)
    actions=re.findall(r'\((choose|erase) ',state)[::-1]
    pts=list(map(int,re.findall(r' (\d+)\)',state)))
    assert len(actions)==len(pts)
    for act,q in zip(actions,pts):
        if act=='choose':set_red(q)
        else:free &= ~(1<<(4*q))
    counts=free*kernel
    one=((high+low)-(counts & (high-low))) & openrows & ~counts
    assert one
    j,e=divmod(((one&-one).bit_length()-1)//4,N)
    candidates=free & (masks[j]<<(4*(e-14*(j+1))))
    assert candidates.bit_count()==1
    return (candidates.bit_length()-1)//4

def build(i,pilot=False,localfile='Proof.lean',destination=home,cap=2200):
    j,ns,h,body,pairs,red,blue=inputs(i)
    ref=(home/'checker.lean.in').read_text('utf8').split('\n',2)[2]
    assert hashlib.sha256(ref.encode()).hexdigest()=='ac1507b0e9d7991417970761afd959a8594b3dabcad250c401d015c80a2e58c7'
    name='OMA.EndpointCertificate'
    prefix=f"""
-- Source: {url}
-- Adapted from the merged proof above and the Apache-2.0 checker by
-- @cole-dexter and @Genbox in proofs/Green14.W_3_15.R1.H2.R1.H2.R2.H3.R1.H4.lean.
-- The initial conditions and the entire branching certificate are new.
-- Each byte gives a position to test. Both colors are required to close.
namespace {name}

"""
    prefix+=ref[:ref.index('private theorem endpoint_blocked_blue')]
    state='⟨blankMask,0,0,0,0,0⟩'
    proof='blank'
    for r in red:
        state=f'(choose {state} {r})'
        proof=f'(choose_compatible {proof} red ⟨by decide, (agree {r}).trans h{r}⟩)'
    blank=sum(1<<(5*p) for p in range(218) if p not in blue)
    prefix+=f'private def blankMask : Nat := {hex(blank)}\nprivate def start := {state}\n\n'
    namefile=f'case{i}'
    if not (temp/(namefile+'.bin')).exists():
        assert visit(red,blue,23,12,2000000,namefile)>0
    data=(temp/(namefile+'.bin')).read_bytes()
    splits=bytes(p for p in data if p<218)
    encode=lambda data: '0x1'+data[::-1].hex()
    ranked=len(splits)>(244000 if i>=100 else 258000)
    central=len(splits)>310000 or i==42324
    symbols=rank_tape(i,red,blue,splits,central) if ranked else splits
    if len(splits)>226000:
        encode,decoder=pack_codes(symbols)
        prefix=prefix.replace('private def actOn',decoder+'private def actOn')
        prefix=prefix.replace('Nat.land code 255','Nat.land (hint code) 255')
        prefix=prefix.replace('Nat.land i 255','Nat.land (hint i) 255')
        prefix=prefix.replace('(fun t ↦ t >>> 8)','nextHint')
        prefix=prefix.replace('Each byte gives a position','Each variable-length hint gives a position')
        if ranked:
            prefix=prefix.replace('Nat.land (hint code) 255','rankedPoint s code')
            prefix=prefix.replace('Nat.land (hint i) 255','rankedPoint st i')
            prefix=prefix.replace('private def actOn',(centralDecoder if central else rankDecoder)+'private def actOn')
    pos=idx=0
    def parse():
        nonlocal pos,idx
        first=idx
        start=pos
        while data[pos]==254:pos+=1
        forced=pos-start
        p=data[pos];pos+=1
        if p==255:return (first,idx,None,None,None,forced)
        assert p<218
        idx+=1
        a=parse();b=parse()
        return first,idx,p,a,b,forced
    root=parse()
    assert idx==len(splits) and pos==len(data)
    parts=[]
    sizes=[]
    chunk,block=(10000,920) if len(splits)>190000 else (3500,290)
    if ranked:chunk,block=12500,1800
    compact=len(splits)>345000
    if compact:
        chunk,block=28000,2100
        cap=2500
    large_forced=[]
    def term(t,s,top=False):
        lo,hi,p,a,b,forced=t
        if not top and hi-lo<=chunk:
            return part(t,s)
        if forced and hi-lo>cap:
            q=forced_position(red,blue,s)
            large_forced.append(q)
            sub=term((lo,hi,p,a,b,forced-1),f'(choose {s} {q})',True)
            return f'(forcedBranch {q} {sub} (checkBlock 0x1 (by decide +kernel)))'
        if hi-lo<block or forced:
            sizes.append(hi-lo)
            code=encode(symbols[lo:hi])
            return f'(checkBlock {code} (by decide +kernel))'
        l=term(a,f'(choose {s} {p})',True)
        r=term(b,f'(erase {s} {p})',True)
        return f'(branch {p} {l} {r})'
    def part(t,s):
        lo,hi,p,a,b,forced=t
        if hi-lo<=chunk or forced:
            val=term(t,s,True)
        else:
            val='(branch '+str(p)+' '+part(a,f'(choose {s} {p})')+' '+part(b,f'(erase {s} {p})')+')'
            if compact and s!='start':return val
        label='chunk'+str(len(parts))
        parts.append(f'set_option maxHeartbeats 80000000 in\nprivate theorem {label} : Closed {s} :=\n  {val}\n\n')
        return label
    final=part(root,'start')
    if large_forced:
        prefix+="""
-- Separate a long forced subtree to bound the size of each kernel check.
-- As with every other branch, the opposite color is checked explicitly.
private theorem forcedBranch {s : State} (p : Nat)
    (red : Closed (choose s p)) (blue : Closed (erase s p)) : Closed s :=
  branch p red blue

"""
    print(j['id'],'splits',len(splits),'parts',len(parts),'blocks',len(sizes),'max',max(sizes))
    finish=ref[ref.index('private theorem endpoint_blocked_blue'):]
    finish=re.sub(r'private theorem finish : .* := by',f'private theorem finish : {ns}.{h} := by',finish)
    intro=['h'+str(n) for n,b in pairs]
    intro.insert(2,'gap')
    finish=re.sub('  intro r h108 .* noRed noBlue','  intro r '+' '.join(intro)+' noRed noBlue',finish)
    if i==41:
        finish=f"""private theorem finish : {ns}.{h} := by
  intro c h108 h121 hEnd gap fixed
  obtain ⟨h91,h93,h97,h99,h101⟩ := fixed
  have agree (n : Nat) : c n = c n := rfl
""" + finish[finish.index('  by_contra no\n  have red : NoRedTriples c'):]
    cov=' ∨ '.join(f't.val = {n}' for n in blue)
    finish+=f"""  have blank : Compatible ⟨blankMask,0,0,0,0,0⟩ c := by
    constructor
    · intro q hq
      by_contra missing
      have cover : ∀ t : Fin board, blankMask.testBit (stride*t.val) ≠ true →
          {cov} := by decide +kernel
      rcases cover ⟨q,hq.1⟩ missing with {' | '.join(['e']*len(blue))}
"""
    for n in blue:
        hyp='hEnd' if n==217 else f'(agree {n}).trans '+(f'h{n}' if n in [a for a,_ in pairs] else f'(gap {n} (by decide) (by decide))')
        finish+=f"""      · change q = {n} at e
        subst q
        have hf : c {n} = false := {hyp}
        exact Bool.false_ne_true (hf.symm.trans hq.2)
"""
    finish+=f"""    all_goals simp
  have initial : Compatible start c := {proof}
  exact {final} c red blue initial

end {name}

theorem OMA.solution : {ns}.{h} := {name}.finish
"""
    prop=f'namespace {ns}\n\ndef {h} : Prop :=\n  {body}\n\nend {ns}\n'
    local='import Mathlib\n\n'+prop
    if pilot:
        local+=prefix+parts[0]+f'end {name}\n#print axioms {name}.chunk0\n'
    else:
        proof=prefix+''.join(parts)+finish
        if compact:
            proof=proof.replace('64 code ≠ 0) : Closed s :=','64 code ≠ 0 := by decide +kernel) : Closed s :=')
            proof=re.sub(r'\(checkBlock (0x\w+) \(by decide \+kernel\)\)',r'(checkBlock \1)',proof)
        local+=proof+f'\n#print {ns}.{h}\n#print OMA.solution\n#print axioms OMA.solution\n'
        sub='import '+j['module']+'\n'+proof
        print(len(sub.encode()),'bytes')
        assert len(sub.encode())<=524288
        dest=destination/j['proofFile']
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(sub,encoding='utf8',newline='\n')
    (home/localfile).write_text(local,encoding='utf8',newline='\n')

if __name__=='__main__':build(int(sys.argv[1]),'pilot' in sys.argv)
