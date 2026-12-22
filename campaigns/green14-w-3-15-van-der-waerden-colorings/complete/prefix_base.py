"""Write the small trusted-facing components of the length-217 derivation.
The same correctness argument for arbitrary row hints is specialized to 217.
The implication to length 218 is checked separately in Lean.
"""
from prefixes import cases217,work,prefix,valid_red,Path,json,sys,itertools
import re
home=Path(__file__).resolve().parent
def save(name,text,permanent=True):
    for base in ((home,work) if permanent else (work,)):
        f=base/(name+'.lean')
        if f.exists() and f.read_text('utf8')!=text:raise RuntimeError('Changed '+str(f))
        f.write_text(text,'utf8',newline='\n')
def kernel():
    s=(home/'Kernel218.lean').read_text('utf8')
    assert s.count('W218')==5
    s=re.sub(r'\b217\b','216',s)
    s=s.replace('W218','W217').replace('def board : Nat := 218','def board : Nat := 217')
    # 218-bit slots for progression masks are unchanged. Padding is harmless.
    s=s.replace('with explicit row witnesses.', 'with explicit row witnesses for the prefix of length 217.')
    return s
def initial(red,blue):
    st=f'(⟨{hex((1<<217)-1-sum(1<<q for q in blue))},0,0,0,0⟩ : State)'
    for x in sorted(red):st=f'(choose {st} {x})'
    return st

def make_base():
    src=kernel()
    src+=r"""

namespace W217

/-- The behavior beyond index 216 is deliberately unrestricted. -/
def Agrees (c : Nat → Bool) (m : Nat) : Prop :=
  ∀ p, p < 217 → c p = m.testBit p

def Listed (index : Nat → Prop) (c : Nat → Bool) : Prop :=
  ∃ m, index m ∧ Agrees c m

def Accounted (index : Nat → Prop) (s : State) : Prop :=
  ∀ c, NoRedTriples c → NoBlueRuns c → Compatible s c → Listed index c

theorem fromBlock {index : Nat → Prop} {s : State} (x : Nat)
    (h : walk s 96 x = 1) : Accounted index s :=
  fun c hr hb hc => False.elim (block x h c hr hb hc)

theorem both {index : Nat → Prop} {s : State} (p : Nat)
    (red : Accounted index (choose s p)) (blue : Accounted index (erase s p)) :
    Accounted index s := by
  intro c hr hb hc
  by_cases hp : HasRed c p
  · exact red c hr hb (choose_compatible hc hr hp)
  · exact blue c hr hb (erase_compatible hc hp)

/-- No more branching is needed if both masks fix the coloring exactly.
The candidate mask gives inclusion in one direction. The reflected marks
are actual red points, giving the reverse inclusion. -/
theorem identify {index : Nat → Prop} {s : State} (m : Nat) (member : index m)
    (cap : s.candidates = m)
    (marks : ∀ i : Fin 217, m.testBit i.val = true →
      s.reflected.testBit (216-i.val) = true) : Accounted index s := by
  intro c _ _ hc
  refine ⟨m,member,?_⟩
  intro p hp
  cases h : m.testBit p with
  | false =>
    apply Bool.eq_false_iff.mpr
    intro hr
    have possible := hc.possible p ⟨hp,hr⟩
    rw [cap] at possible
    have bad : m.testBit p = true := by simpa [stride] using possible
    exact Bool.false_ne_true (h.symm.trans bad)
  | true =>
    obtain ⟨q,hq,he⟩ := hc.reflect _ (marks ⟨p,hp⟩ h)
    have qlt := hq.1
    simp only [board, stride] at he qlt
    have eq : q = p := by omega
    exact eq ▸ hq.2

#print identify
#print axioms identify
#print fromBlock
#print axioms fromBlock
#print both
#print axioms both

end W217
"""
    return src

if __name__=='__main__':save('Core217',make_base())
