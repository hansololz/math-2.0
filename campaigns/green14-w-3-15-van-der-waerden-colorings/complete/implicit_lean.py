"""Implicit tails. Automatic branches are validated by the same two-color rule."""
import sys,textwrap
from compact_pack import *
from dp import profile,optimise

def kernel_implicit(decoder='',rank=0,mode=1):
    s=compact(decoder,rank)
    before,body=s.split('def walk ',1)
    before+="""
/- When a split has no hint, pick the upper point of the first pair in an
unhit row. Soundness uses only the two recursive contradiction proofs. -/
def automatic (s : State) : Nat :=
  let counts := Nat.mul (Nat.add s.candidates s.marked) kernel
  let high := Nat.shiftLeft rails 4
  let small := Nat.land counts (Nat.mul 15 rails)
  let available := Nat.xor high (Nat.land counts high)
  let pairs := Nat.land (Nat.sub (Nat.mul 18 rails) small) available
  let marked := Nat.land (Nat.mul s.marked kernel) (Nat.mul 15 rails)
  let mask := Nat.land pairs (Nat.sub high marked)
  let j := Nat.land (Nat.shiftRight decode (Nat.mul 12 (Nat.mod (firstBit mask) 3299))) 4095
  let free := remaining s (Nat.shiftRight j 4) (Nat.land j 15)
  readPoint (Nat.xor free (firstBit free))

def selectPoint (s : State) (x : Nat) : Nat :=
  if Nat.beq x 1 then automatic s else rankedPoint s (Nat.shiftRight x 1)

def consume (x : Nat) : Nat :=
  if Nat.beq x 1 then 1 else nextHint (Nat.shiftRight x 1)

/- A zero tag uses the implicit policy for this subtree. The remaining
stream is returned only if a complete replay with sentinel 1 succeeds.
A one tag supplies a split hint unless only the sentinel remains. -/
"""
    if mode==0:
        before=before.replace('upper point','lower point').replace('readPoint (Nat.xor free (firstBit free))','readPoint (firstBit free)')
    elif mode==2:
        before=before.replace('upper point','more central point').replace('  readPoint (Nat.xor free (firstBit free))','''  let low := readPoint (firstBit free)
  let upper := readPoint (Nat.xor free (firstBit free))
  if Nat.ble (Nat.add low upper) 217 then upper else low''')
    else:assert mode==1
    body=body.replace('rankedPoint s x','selectPoint s x').replace('nextHint x','consume x')
    chunk=section(body,'      match walk','    else\n      let a')
    body=body.replace(chunk,"""      if Nat.beq (Nat.land x 1) 0 then
        if Nat.beq (walk s fuel 1) 0 then 0 else Nat.shiftRight x 1
      else
"""+textwrap.indent(chunk,'  '))
    chunk=section(body,'      cases hl : walk','    · rw [ite_eq_right (fun e => hd')
    body=body.replace(chunk,"""      by_cases hm : Nat.land x 1 = 0
      · rw [ite_eq_left (Nat.beq_eq.mpr hm)] at ok
        apply ih s 1 _ hc
        intro hz
        rw [ite_eq_left (Nat.beq_eq.mpr hz)] at ok
        exact ok rfl
      · rw [ite_eq_right (fun e => hm (Nat.beq_eq.mp e))] at ok
"""+textwrap.indent(chunk,'  '))
    return before+'def walk '+body

def build_core():
    text='import Init\n\n'+kernel_implicit()+'#print walk_sound\n#print axioms walk_sound\n#print block\n#print axioms block\nend Compact218\n'
    (work/'Implicit218.lean').write_text(text,'utf8',newline='\n')
    print('Implicit218',len(text.encode()),flush=True)


class Compressed:
    """Slice at original split boundaries. Ignore the rest of an automatic subtree."""
    def __init__(self,marks,syms,meta,rank):
        self.cuts=[-1]*(len(syms)+1)
        self.tokens=[]
        i=0
        while i<len(syms):
            self.cuts[i]=len(self.tokens)
            if marks[i]:
                self.tokens.append(-1)
                i=meta[3*i+2]
            else:
                self.tokens.append(syms[i])
                i+=1
        self.cuts[-1]=len(self.tokens)
        plain=[p for p in self.tokens if p>=0]
        self.dict={-1:(1,0)}
        self.decoder=''
        if rank:
            enc,self.decoder=pack_codes(plain)
            for p in set(plain):
                code=int(enc([p]),16)
                n=code.bit_length()-1
                self.dict[p]=(n+1,(code^(1<<n))*2+1)
        else:
            for p in set(plain):self.dict[p]=(9,p*2+1)
        print(len(syms),'splits,',len(plain),'explicit and',len(self.tokens)-len(plain),'automatic groups.',flush=True)
    def __getitem__(self,sl):
        i=self.cuts[sl.start];j=self.cuts[sl.stop]
        assert 0<=i<=j
        return self.tokens[i:j]
    def encode(self,b):
        val=1
        for p in reversed(b):
            if val==1 and p<0:continue
            width,k=self.dict[p]
            val=(val<<width)+k
        return hex(val)

def plan(key,rank=0,mode=1,penalty=.8):
    red,blue,tok,end,pos,splits=decode_tree(key)
    stats=profile(key)
    if rank:
        from red import ranked
        syms=ranked(red,blue,splits,rank==2)
    else:syms=splits
    b,n,m=optimise(stats,[mode],penalty,5.5 if rank else 8.)
    print('Estimate bits/split and size ratio',round(b,3),round(n,3),flush=True)
    comp=Compressed(m,syms,stats[1],rank)
    return red,blue,tok,end,pos,comp

def pilot_implicit(cap):
    red,blue,tok,end,pos,comp=plan('x166540')
    name='Auto'+str(cap)
    code='import Implicit218\nnamespace Compact218.'+name+'\n\n'+start_state(red,blue)
    code+=prove(tok,end,pos,comp,cap=cap,chunk=4200,skip=2,encode=comp.encode)
    code+='#print done\n#print axioms done\nend Compact218.'+name+'\n'
    print(name,len(code.encode()),flush=True)
    (work/(name+'.lean')).write_text(code,'utf8',newline='\n')

if __name__=='__main__':
    if len(sys.argv)==1:build_core()
    else:
        for arg in sys.argv[1:]:pilot_implicit(int(arg))

