"""A small-certificate variation on Kernel218. The input bytes hint splits only.
The big-integer convolution selects an untrusted candidate row. A separate
intersection test validates each selected row before using it in a proof.
Run in the project venv from the root. This module does not contact the site.
"""
from pathlib import Path
import re,sys,os
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home.parent))
from generate import pack_codes,rankDecoder,centralDecoder
from mirror import work
source=(home/'Kernel218.lean').read_text('utf8')
ref=(home.parent/'checker.lean.in').read_text('utf8')
def section(s,a,b):
    return s[s.index(a):s.index(b)]

def guess():
    rails=sum(1<<(5*(218*(d-1)+e)) for d in range(1,16)for e in range(14*d,218))
    kernel=sum(1<<(5*(218*(d-1)+t*d)) for d in range(1,16) for t in range(15))
    assert rails.bit_count()==1590 and kernel.bit_count()==225
    # A set bit in field j is the highest bit of that 5-bit field.
    keys=[pow(2,5*j+4,3299)for j in range(3270)]
    assert len(set(keys))==3270
    table=sum((16*a+d)<<(12*keys[218*(d-1)+a+14*d]) for d in range(1,16)for a in range(218-14*d))
    pkeys=[pow(2,5*j,227)for j in range(218)]
    assert len(set(pkeys))==218
    pts=sum(j<<(8*k) for j,k in enumerate(pkeys))
    return f"""
/- Valid progression ends occupy fields 218*(d-1)+e. Each count uses five
bits. A selected zero or singleton is rechecked against the actual board. -/
def rails : Nat := {hex(rails)}
def kernel : Nat := {hex(kernel)}
def decode : Nat := {hex(table)}
def pts : Nat := {hex(pts)}

def firstBit (x : Nat) : Nat := Nat.xor x (Nat.land x (Nat.sub x 1))

def readPoint (m : Nat) : Nat :=
  Nat.land (Nat.shiftRight pts (Nat.mul 8 (Nat.mod m 227))) 255

def quickRow (s : State) : Nat :=
  let counts := Nat.mul (Nat.add s.candidates s.marked) kernel
  let railsHigh := Nat.shiftLeft rails 4
  let small := Nat.land counts (Nat.mul 15 rails)
  let available := Nat.xor railsHigh (Nat.land counts railsHigh)
  let emptyRows := Nat.land (Nat.sub railsHigh small) available
  let mask := if Nat.beq emptyRows 0 then
    Nat.land (Nat.sub (Nat.add railsHigh rails) small) available else emptyRows
  Nat.land (Nat.shiftRight decode (Nat.mul 12 (Nat.mod (firstBit mask) 3299))) 4095

def dOf (s : State) : Nat := Nat.land (quickRow s) 15
def aOf (s : State) : Nat := Nat.shiftRight (quickRow s) 4
def forced (s : State) := readPoint (remaining s (aOf s) (dOf s))

"""

def compact(decoder='',rank=0):
    intro=section(source,'-- Source:','/-!')
    intro=intro.replace('with explicit row witnesses.','with recomputed row witnesses.')
    pre=section(ref,'private def board','/- Field')
    bases=sum(1<<(1090*d+5*t*d)for d in range(1,16)for t in range(15))
    pre+=f"""
def lineMasks : Nat := {hex(bases)}
def baseMask (d : Nat) : Nat :=
  Nat.land (Nat.shiftRight lineMasks (Nat.mul 1090 d)) {hex((1<<1090)-1)}

"""
    pre+=section(source,'def progression','def quickPoint')
    pre=pre.replace('by simp [stride]; exact hne','by unfold stride; omega')
    pre+=section(ref,'private def quickPoint','private def quickRow')
    pre=pre.replace('private ','')+guess()
    if decoder:
        pre+=decoder.replace('private ','')
        if rank:
            pre+='def findIndex (m : Nat) := readPoint (Nat.shiftRight m 4)\n'
            pre+=(centralDecoder if rank==2 else rankDecoder).replace('private ','')
        else:
            pre+='def rankedPoint (_ : State) (x : Nat) := Nat.land (hint x) 255\n'
    else:
        pre+='def rankedPoint (_ : State) (x : Nat) := Nat.land x 255\ndef nextHint (x : Nat) := Nat.shiftRight x 8\n'
    walk=section(source,'def walk','#print axioms')
    walk=walk.replace('dOf x','dOf s').replace('aOf x','aOf s')
    walk=walk.replace('Nat.shiftRight x 12','nextHint x').replace('(Nat.shiftRight x 20)','x').replace('Nat.shiftRight x 20','x')
    walk=walk.replace('pOf x','rankedPoint s x')
    walk=walk.replace('let row := remaining s a d','let row := remaining s a d\n        let p := forced s')
    i=walk.index('        by_cases hs : remaining')
    walk=walk[:i]+walk[i:].replace('rankedPoint s x','forced s')
    return intro+'namespace Compact218\n\n'+pre+'\n'+walk

def generate():
    code='import Init\n\n'+compact()+'#print walk_sound\n#print axioms walk_sound\n#print block\n#print axioms block\nend Compact218\n'
    (work/'Compact218.lean').write_text(code,'utf8',newline='\n')
    print('size',len(code.encode()))

if __name__=='__main__':generate()
