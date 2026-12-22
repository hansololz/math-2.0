"""Construct a proof covering every coloring under reversal, and the final join.
The cover is proved in Lean with 19 explicit closed-state premises.
No reliance on the correctness of the Python case enumeration.
"""
from mirror import cases,Path,work
import itertools
from pack import initial
pre="""import Kernel218

namespace W218

def flip (c : Nat → Bool) (i : Nat) := c (217-i)

theorem flipRed {c : Nat → Bool} (h : NoRedTriples c) : NoRedTriples (flip c) := by
  intro a d hd bound t
  unfold board at bound
  apply h (217-(a+2*d)) d hd (by unfold board; omega)
  unfold flip at t
  rw [show 217-(a+2*d)+d = 217-(a+d) by omega,
      show 217-(a+2*d)+2*d = 217-a by omega]
  exact ⟨t.2.2, t.2.1, t.1⟩

theorem flipBlue {c : Nat → Bool} (h : NoBlueRuns c) : NoBlueRuns (flip c) := by
  intro a d hd bound
  unfold board at bound
  obtain ⟨t, ht⟩ := h (217-(a+14*d)) d hd (by unfold board; omega)
  refine ⟨⟨14-t.val, by omega⟩, ?_⟩
  change c (217-(a+(14-t.val)*d)) = true
  have hle := Nat.mul_le_mul_right d (show t.val ≤ 14 by omega)
  rw [Nat.sub_mul, show 217-(a+(14*d-t.val*d)) = 217-(a+14*d)+t.val*d by omega]
  exact ht

def initial : State := ⟨(1 <<< 218)-1,0,0,0,0⟩

theorem allPossible (c : Nat → Bool) : Compatible initial c := by
  constructor
  · intro q hq
    have all : ∀ i : Fin board, initial.candidates.testBit (stride*i.val) = true := by decide +kernel
    exact all ⟨q,hq.1⟩
  all_goals simp [initial]

theorem restrictBlue {s : State} {c : Nat → Bool} (hc : Compatible s c)
    {i : Nat} (hi : c i = false) : Compatible (erase s i) c := by
  apply erase_compatible hc
  intro hr
  exact Bool.false_ne_true (hi.symm.trans hr.2)

"""
def build(depth=4):
    states=cases(depth)
    body=pre
    for k,(r,b) in states.items():
        args=' '.join(f'(h{v} : c {v} = '+('true' if v in r else 'false')+')'for v in r+b)
        term='(allPossible c)'
        for v in b:term=f'(restrictBlue {term} (i := {v}) h{v})'
        for v in sorted(r):term=f'(choose_compatible {term} hr (p := {v}) ⟨by decide,h{v}⟩)'
        body+=f'theorem state{k} (c : Nat → Bool) (hr : NoRedTriples c)\n    {args} :\n    Compatible {initial(r,b)} c :=\n  {term}\n\n'
    def stop(k,rev,colors):
        flip=lambda v:217-v if rev else v
        r,b=states[k]
        assert all(colors[flip(v)] is (v in r) for v in r+b)
        args=' '.join('h'+str(flip(v))for v in r+b)
        fun='(flip c) (flipRed hr)' if rev else 'c hr'
        blue='(flipBlue hb)' if rev else 'hb'
        return f'exact closed{k} {fun} {blue} (state{k} {fun} {args})'
    def dead(colors):
        for a,d in itertools.product(sorted(colors),range(1,5)):
            if all(colors.get(a+d*i,False) for i in range(3)):
                return f'exact hr {a} {d} (by decide) (by decide) ⟨h{a},h{a+d},h{a+2*d}⟩'
    def tree(prefix,colors):
        if len(prefix)==depth:return stop('T'+prefix,False,colors)
        x=108-len(prefix)
        y=217-x
        chunks=[f'cases h{x} : c {x} <;> cases h{y} : c {y}']
        for a,b in itertools.product([False,True],repeat=2):
            d={**colors,x:a,y:b}
            answer=dead(d)
            if not answer:
                if a!=b:answer=stop('L'+prefix,b,d)
                else:answer=tree(prefix+str(int(a)),d)
            chunks.append('· '+answer.replace('\n','\n  '))
        return '\n'.join(chunks)
    body+='set_option maxHeartbeats 3000000 in\ntheorem coverage\n'
    for k,(r,b) in states.items():body+=f'    (closed{k} : Closed {initial(r,b)})\n'
    body+='    (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) : False := by\n  '+tree('',{}).replace('\n','\n  ')+'\n\n#print coverage\n#print axioms coverage\nend W218\n'
    return body.replace('stateT0000 (c : Nat → Bool) (hr :', 'stateT0000 (c : Nat → Bool) (_hr :')
def final(depth=4):
    keys=list(cases(depth))
    return ('import Connect218\nimport Cover218\n'+''.join(f'import C{k}\n'for k in keys)+
    '\nnamespace Green14\nopen W218\n\ntheorem W_3_15 : W 3 15 = 218 :=\n  conclude (coverage '+' '.join('C'+k for k in keys)+')\n\n#print W_3_15\n#print axioms W_3_15\nend Green14\n')
if __name__=='__main__':
    for name,s in [('Cover218',build()),('GreenFourteen',final())]:
        for parent in (Path(__file__).resolve().parent,work):
            (parent/(name+'.lean')).write_text(s,'utf8',newline='\n')
