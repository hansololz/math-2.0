"""A Lean cover for the independent prefix enumeration. The final conclusion is
the impossibility of extending any good 217-prefix to either color at 218.
"""
from prefix_base import *
from prefixes import verify_solution
from lower import red_example
from cover import pre

def get_models():
    d=[]
    for key,(r,b)in cases217().items():
        info=json.loads((prefix/(key+'.json')).read_bytes())
        assert (r,b)==(info['red'],info['blue'])
        assert info['stats'][0]==len(info['wins'])
        for x in info['wins']:
            assert all(verify_solution(int(x,16),r,b))
            d.append(int(x,16))
    assert len(d)==len(set(d))>0
    return sorted(d)
def catalogue(values):
    predicate=' ∨\n  '.join('m = '+hex(m)for m in values)
    return """import Core217
namespace W217

abbrev catalogue (m : Nat) : Prop :=
  """+predicate+"""

end W217
"""
def cover():
    cases=cases217()
    body=pre.replace('import Kernel218','import Catalogue217').replace('W218','W217')
    body=re.sub(r'\b217\b','216',body)
    body=body.replace('1 <<< 218','1 <<< 217')
    for k,(r,b)in cases.items():
        args=' '.join(f'(h{v} : c {v} = '+('true' if v in r else 'false')+')'for v in r+b)
        term='(allPossible c)'
        for v in b:term=f'(restrictBlue {term} (i := {v}) h{v})'
        for v in sorted(r):term=f'(choose_compatible {term} hr (p := {v}) ⟨by decide,h{v}⟩)'
        body+=f'theorem start{k} (c : Nat → Bool) (hr : NoRedTriples c)\n    {args} :\n    Compatible {initial(r,b)} c :=\n  {term}\n\n'
    body=body.replace('startE00000 (c : Nat → Bool) (hr :','startE00000 (c : Nat → Bool) (_hr :')
    def stop(k,rev,colors):
        flip=lambda v:216-v if rev else v
        r,b=cases[k]
        assert all(colors[flip(v)]is(v in r)for v in r+b)
        args=' '.join('h'+str(flip(v))for v in r+b)
        fun='(flip c) (flipRed hr)'if rev else 'c hr'
        blue='(flipBlue hb)'if rev else 'hb'
        tag='Or.inr'if rev else 'Or.inl'
        return f'exact {tag} (seen{k} {fun} {blue} (start{k} {fun} {args}))'
    def dead(colors):
        for a,d in itertools.product(sorted(colors),range(1,5)):
            if all(colors.get(a+d*i,False)for i in range(3)):
                return f'exact False.elim (hr {a} {d} (by decide) (by decide) ⟨h{a},h{a+d},h{a+2*d}⟩)'
    def tree(word,colors):
        if len(word)==5:return stop('E'+word,False,colors)
        x=108-len(word)
        y=216-x
        chunks=[f'cases h{x} : c {x} <;> cases h{y} : c {y}']
        for a,b in itertools.product([False,True],repeat=2):
            d={**colors,x:a,y:b}
            answer=dead(d)
            if not answer:
                if a!=b:answer=stop('D'+word,b,d)
                else:answer=tree(word+str(int(a)),d)
            chunks.append('· '+answer.replace('\n','\n  '))
        return '\n'.join(chunks)
    body+='set_option maxHeartbeats 4000000 in\ntheorem coverage\n'
    for k,(r,b)in cases.items():body+=f'    (seen{k} : Accounted catalogue {initial(r,b)})\n'
    body+='    (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) :\n    Listed catalogue c ∨ Listed catalogue (flip c) := by\n  cases h108 : c 108\n'
    for i in ['0','1']:body+='  · '+tree(i,{108:i=='1'}).replace('\n','\n    ')+'\n'
    body+='\n#print coverage\n#print axioms coverage\nend W217\n'
    return body

def join():
    names=['A'+k for k in cases217()]
    return ('import Coverage217\n'+''.join(f'import {k}\n'for k in names)+"""
namespace W217

theorem classified (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) :
    Listed catalogue c ∨ Listed catalogue (flip c) :=
  coverage """+' '.join(names)+""" c hr hb

#print classified
#print axioms classified
end W217
""")

def bridge(values):
    z="""import Coverage217
import Kernel218

namespace W217

/-- Either choice at 218 would create a forbidden progression. -/
def Blocked (c : Nat → Bool) : Prop :=
    (∃ d : Fin 109, 0 < d.val ∧ c (217-2*d.val) = true ∧ c (217-d.val) = true) ∧
    (∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14, c (217-(14-t.val)*d.val) = false)

set_option maxHeartbeats 8000000 in
theorem catalogue_blocks {m : Nat} (hm : catalogue m) :
    Blocked m.testBit ∧ Blocked (flip m.testBit) := by
  unfold catalogue at hm
  rcases hm with """+' | '.join('rfl'for _ in values)+"""
  all_goals unfold Blocked
  all_goals decide +kernel

theorem transport {c q : Nat → Bool} (eq : ∀ i, i < 217 → c i = q i)
    (h : Blocked q) : Blocked c := by
  obtain ⟨⟨d,hd,a,b⟩,⟨e,he,run⟩⟩ := h
  refine ⟨⟨d,hd,?_,?_⟩,⟨e,he,?_⟩⟩
  · rw [eq _ (by omega)]
    exact a
  · rw [eq _ (by omega)]
    exact b
  · intro t
    have mul := Nat.mul_pos (by omega : 0 < 14-t.val) he
    rw [eq _ (by omega)]
    exact run t

theorem cannot_extend {c : Nat → Bool} (bad : Listed catalogue c ∨ Listed catalogue (flip c)) :
    Blocked c := by
  rcases bad with ⟨m,hm,ok⟩ | ⟨m,hm,ok⟩
  · exact transport ok (catalogue_blocks hm).1
  · apply transport _ (catalogue_blocks hm).2
    intro i hi
    have h := ok (216-i) (by omega)
    unfold flip at *
    rw [show 216-(216-i) = i by omega] at h
    exact h

theorem no_218 (cover : ∀ c, NoRedTriples c → NoBlueRuns c →
    Listed catalogue c ∨ Listed catalogue (flip c)) (c : Nat → Bool)
    (hr : W218.NoRedTriples c) (hb : W218.NoBlueRuns c) : False := by
  have r : NoRedTriples c := by
    intro a d hd h
    exact hr a d hd (Nat.lt_trans h (by decide : board < W218.board))
  have b : NoBlueRuns c := by
    intro a d hd h
    exact hb a d hd (Nat.lt_trans h (by decide : board < W218.board))
  obtain ⟨⟨d,hd,x,y⟩,⟨e,he,run⟩⟩ := cannot_extend (cover c r b)
  cases last : c 217 with
  | true =>
    have fin : 217-2*d.val+2*d.val = 217 := by omega
    have mid : 217-2*d.val+d.val = 217-d.val := by omega
    exact hr (217-2*d.val) d.val hd (by unfold W218.board; omega)
      ⟨x,mid.symm ▸ y,fin.symm ▸ last⟩
  | false =>
    obtain ⟨t,hit⟩ := hb (217-14*e.val) e.val he (by unfold W218.board; omega)
    by_cases stop : t.val = 14
    · rw [stop,show 217-14*e.val+14*e.val = 217 by omega,last] at hit
      contradiction
    · have bound := Nat.mul_le_mul_right e.val (show t.val ≤ 14 by omega)
      have eq : 217-(14-t.val)*e.val = 217-14*e.val+t.val*e.val := by
        rw [Nat.sub_mul]
        omega
      have miss := run ⟨t.val,by omega⟩
      change c (217-(14-t.val)*e.val) = false at miss
      rw [eq,hit] at miss
      contradiction

#print catalogue_blocks
#print axioms catalogue_blocks
#print cannot_extend
#print axioms cannot_extend
#print no_218
#print axioms no_218
end W217
"""
    return z

def final():
    return """import Connect218
import Classified217
import Extend217

namespace Green14

theorem W_3_15 : W 3 15 = 218 :=
  W218.conclude (W217.no_218 W217.classified)

#print W_3_15
#print axioms W_3_15
end Green14
"""

if __name__=='__main__':
    values=get_models()
    for name,text in [('Catalogue217',catalogue(values)),('Coverage217',cover()),
        ('Extend217',bridge(values)),('Classified217',join()),('ViaPrefix',final())]:
        save(name,text)
