"""Generate a self-contained kernel-speed pilot. No axiom or unchecked cast."""
from mirror import work,Path
import re
home=Path(__file__).resolve().parent
common=(home.parent/'checker.lean.in').read_text('utf8')
def section(a,b):
    return common[common.index(a):common.index(b)]
def generate():
    # Derived from the Apache 2.0 checker of cole-dexter and Genbox.
    pre=section('private def board','/- Field').replace('stride : Nat := 5','stride : Nat := 1')
    pre=pre.replace('  marked : Nat\n','').replace('   s.marked ||| q,\n','')
    bases=sum((1<<(218*d+t*d)) for d in range(1,16) for t in range(15))
    pre+=f"""
def lineMasks : Nat := {hex(bases)}

def baseMask (d : Nat) : Nat :=
  Nat.land (Nat.shiftRight lineMasks (Nat.mul 218 d)) {hex((1<<218)-1)}

def progression (a d : Nat) : Nat := Nat.shiftLeft (baseMask d) (stride*a)

def remaining (s : State) (a d : Nat) : Nat :=
  Nat.land s.candidates (progression a d)

"""
    facts=section('private def HasRed','private inductive Action')
    facts=facts.replace('(bases[d.val-1]!)','(baseMask d.val)').replace('  simp only [remaining, progression,','  change (s.candidates &&& (baseMask d <<< (stride*a))).testBit (stride*(a+t.val*d)) = true\n  simp only [')
    facts=facts.replace('Nat.shiftLeft 1 (Nat.mul 1 p)','Nat.shiftLeft 1 p')
    fast=section('private def quickPoint','private def quickRow')
    fast=fast.replace('Nat.mul 5 p','Nat.mul 1 p').replace('Nat.mul 10 p','Nat.mul 2 p').replace('1085','217').replace('Nat.mul 5 (Nat.div','Nat.mul 1 (Nat.div')
    fast=fast.replace('Nat.lor s.marked bit, ','')
    start=common[:common.index('private def board')].replace('Excerpt for generation only.','Modified checker with explicit row witnesses.')
    b='import Mathlib\n\n'+start+'namespace W218\n\n'+(pre+facts+fast).replace('private ','')
    return b

def load_small():
    from replay import forbidden,through,high,low,kernel,masks
    from itertools import islice
    data=(work/'x166540.bin').read_bytes()
    reds=[108,111,134,217];blues=[109,110]
    opens=high
    free=sum(1<<(4*q)for q in range(218) if q not in blues)
    def add(q,free,op,rr):
        assert free & (1<<(4*q))
        free ^= 1<<(4*q)
        for i in rr:free &= ~forbidden[i][q]
        return free,op & ~through[q],rr+(q,)
    state=free,opens,()
    for q in reds:state=add(q,*state)
    def rec(free,op,rr,path):
        nonlocal pos
        k=data[pos];pos+=1
        if k==255 or k==254:
            cnt=free*kernel
            avail=op & ~cnt
            lo=cnt & (high-low)
            empty=(high-lo)&avail
            units=(high+low-lo)&avail
            assert (k==255)==bool(empty)
            mask=empty or units
            j,e=divmod(((mask&-mask).bit_length()-1)//4,218)
            d=j+1;a=e-14*d
            rem=free & (masks[j]<<(4*a))
            assert rem.bit_count()==(k==254)
            q=(rem.bit_length()-1)//4 if k==254 else 255
            word=q+(d<<8)+(a<<12)
            if k==255:return (1,None,None,q,word,20,str(path))
            left=rec(*add(q,free,op,rr),'(choose '+path+' '+str(q)+')')
            return (left[0],left,None,q,word,20,path)
        assert k<218
        left=rec(*add(k,free,op,rr),'(choose '+path+' '+str(k)+')')
        right=rec(free^(1<<(4*k)),op,rr,'(erase '+path+' '+str(k)+')')
        return (left[0]+right[0],left,right,k,k,12,path)
    pos=0;root='start'
    while True:
        start=pos; end=pos;need=1
        while need:
            i=data[end];end+=1
            need+=1 if i<218 else -1 if i==255 else 0
        if data.count(255,start,end)<=18500:break
        q=data[pos]
        assert q<218
        pos+=1
        state=add(q,*state)
        root='(choose '+root+' '+str(q)+')'
    initial='⟨'+hex(sum(1<<q for q in range(218) if q not in blues))+',0,0,0,0⟩'
    for q in reds:initial='(choose '+initial+' '+str(q)+')'
    return initial,rec(*state,root)

def tokens(t):
    yield t[4],t[5]
    if t[1]:yield from tokens(t[1])
    if t[2]:yield from tokens(t[2])

def pilot(cap):
    initial,t=load_small()
    blocks=[]
    def go(t):
        if t[0]<=cap or t[2] is None:
            word=1
            for x,n in reversed(list(tokens(t))):word=word<<n|x
            blocks.append((t[0],t[-1],hex(word)))
        else:go(t[1]);go(t[2])
    go(t)
    k='Pilot'+str(cap)
    s='import Core218\nnamespace W218\n\ndef start : State := '+initial+'\n\n'
    for i,(n,x,word) in enumerate(blocks):
        s+=f'set_option maxHeartbeats 80000000 in\ntheorem test{i} : walk {x} 64 {word} = 1 := by decide +kernel\n'
    s+='\n#print axioms test0\nend W218\n'
    print(k,t[0],len(blocks),max(b[0]for b in blocks),len(s),flush=True)
    (work/(k+'.lean')).write_text(s,'utf8',newline='\n')
if __name__=='__main__':
    import sys
    code=generate()+(home/'Walk.lean.in').read_text('utf8')+'\nend W218\n'
    (work/'Core218.lean').write_text(code,'utf8',newline='\n')
    for k in sys.argv[1:]:pilot(int(k))
