"""Local robustness checks of the red-endpoint steps. Never submit over an active PR."""
from compact_pack import *
from replay import verify

def bridge(j,red,blue,as_lemma=False):
    h=j['h']
    ns=j['namespace']
    full=j['target']
    pairs=[(108,'true' if 'r 108 = true' in j['body'] else 'false')]
    pairs+= [(int(i),b)for i,b in re.findall(r'r \(Fin.ofNat 217 (\d+)\) = (true|false)',j['body'])]
    top=pairs[1][0]
    assert sorted(red)==sorted([i for i,b in pairs if b=='true']+[217])
    assert sorted(blue)==sorted([i for i,b in pairs if b=='false']+list(range(109,top)))
    args=['h'+str(n) for n,b in pairs]
    args.insert(2,'gap')
    proof='blank'
    for q in sorted(red):
        e='hEnd' if q==217 else f'(agree {q}).trans h{q}'
        proof=f'(choose_compatible {proof} red ⟨by decide, {e}⟩)'
    mask=[n for n,b in pairs if b=='false']
    cov=' ∨ '.join([f't.val = {x}' for x in mask]+[f'(108 < t.val ∧ t.val < {top})'])
    extra=' (done : Closed start)' if as_lemma else ''
    code=f"""/- A red extension at index 217 would be valid unless it completes
a red three-term progression. The certificate rules out that extension. -/
theorem finish{extra} : {ns}.{h} := by
  intro r {' '.join(args)} noRed noBlue
  apply Classical.byContradiction
  intro no
  let c (i : Nat) := if h : i < 217 then r ⟨i,h⟩ else true
  have agree (i : Fin 217) : c i.val = r i := by simp [c, i.isLt]
  have hEnd : c 217 = true := by simp [c]
  have color_at (p : Nat) (hp : p < 217) : c p = r (Fin.ofNat 217 p) := by
    have index : Fin.ofNat 217 p = ⟨p,hp⟩ := Fin.ext (Nat.mod_eq_of_lt hp)
    rw [index]
    exact agree ⟨p,hp⟩
  have red : NoRedTriples c := by
    intro a d hd hb hm
    unfold board at hb
    have mono (t : Nat) (ht : t ≤ 2) : c (a+t*d) = true := by
      rcases (show t = 0 ∨ t = 1 ∨ t = 2 by omega) with he | he | he
      · simpa [he] using hm.1
      · simpa [he] using hm.2.1
      · simpa [he] using hm.2.2
    by_cases inside : a+2*d < 217
    · apply noRed ⟨a, by omega⟩ ⟨d, by omega⟩ hd inside
      intro t
      have ht : t.val ≤ 2 := by omega
      have hlt := Nat.mul_le_mul_right d ht
      have within : a+t.val*d < 217 := by omega
      rw [← color_at _ within]
      exact mono _ ht
    · have last : a+2*d = 217 := by omega
      apply no
      refine ⟨⟨d, by omega⟩, hd, ?_⟩
      intro t
      have ht : t.val ≤ 1 := by omega
      have hlt := Nat.mul_le_mul_right d ht
      have within : a+t.val*d < 217 := by omega
      have same : 217 - (2-t.val)*d = a+t.val*d := by
        rw [Nat.sub_mul]
        omega
      rw [show 217-(2-t.val)*d = a+t.val*d from same, ← color_at _ within]
      exact mono _ (by omega)
  have blue : NoBlueRuns c := by
    intro a d hd hb
    unfold board at hb
    by_cases inside : a+14*d < 217
    · apply Classical.byContradiction
      intro none
      apply noBlue ⟨a, by omega⟩ ⟨d, by omega⟩ hd inside
      intro t
      have ht : t.val ≤ 14 := by omega
      have hlt := Nat.mul_le_mul_right d ht
      have within : a+t.val*d < 217 := by omega
      rw [← color_at _ within]
      exact Bool.eq_false_iff.mpr (fun ht' => none ⟨t,ht'⟩)
    · have last : a+14*d = 217 := by omega
      exact ⟨14, show c (a+14*d) = true from last.symm ▸ hEnd⟩
  have blank : Compatible ⟨blankMask,0,0,0,0,0⟩ c := by
    constructor
    · intro q hq
      apply Classical.byContradiction
      intro missing
      have cover : ∀ t : Fin board, blankMask.testBit (stride*t.val) ≠ true →
          {cov} := by decide +kernel
      rcases cover ⟨q,hq.1⟩ missing with {' | '.join(['e']*(len(mask)+1))}
"""
    for n in mask:
        code+=f"""      · change q = {n} at e
        subst q
        have hf : c {n} = false := (agree {n}).trans h{n}
        exact Bool.false_ne_true (hf.symm.trans hq.2)
"""
    code+=f"""      · change 108 < q ∧ q < {top} at e
        have hf : c q = false :=
          (agree ⟨q, by omega⟩).trans (gap ⟨q, by omega⟩ e.1 e.2)
        exact Bool.false_ne_true (hf.symm.trans hq.2)
    all_goals simp
  have initial : Compatible start c := {proof}
  exact done c red blue initial

end Compact218
"""
    if not as_lemma:code+=f'\ntheorem OMA.solution : {ns}.{h} := Compact218.finish\n'
    return code

def ranked(red,blue,splits,central):
    # Convert a physical split to its free rank. No trust placed in the codec.
    symbols=bytearray()
    def trace(free,p):
        if central:
            if p<109:i=((free>>(4*(p+1)))&((1<<(4*(108-p)))-1)).bit_count()
            else:i=109+((free>>(4*109))&((1<<(4*(p-109)))-1)).bit_count()
        else:
            off=p&240
            i=off+((free>>(4*off))&((1<<(4*(p-off)))-1)).bit_count()
        symbols.append(i)
    verify(red,blue,splits,trace)
    assert len(symbols)==len(splits)
    return bytes(symbols)

def construct(key,pilot,rank=0,cap=480,chunk=6000,style='Red'):
    j=json.loads((home/'red_targets.json').read_bytes())[key]
    ns=j['namespace']
    h=j['h']
    red,blue,tok,end,pos,splits=decode_tree(key)
    if rank:
        symbols=ranked(red,blue,splits,rank==2)
        encode,decoder=pack_codes(symbols)
    else:
        symbols=splits;encode=None;decoder=''
    body=compact(decoder,rank)+start_state(red,blue)
    if not pilot:body+=prove(tok,end,pos,symbols,cap,chunk,encode)
    body+=bridge(j,red,blue,pilot)
    body=re.sub(r'^(def|theorem|structure) (?!OMA\.solution)',r'private \1 ',body,flags=re.M)
    body=body.replace('private def  ','private def ').replace('private theorem  ','private theorem ').replace('private structure  ','private structure ')
    tag=('Bridge' if pilot else style)+key[1:]
    source='import OMAReductions.'+ns.split('.')[1]+'\n\n'+body
    name='Compact218.finish' if pilot else 'OMA.solution'
    local=('import '+('Init' if pilot else 'Mathlib')+f"\n\nnamespace {ns}\n\ndef {h} : Prop :=\n  "+j['body']+f'\n\nend {ns}\n\n'
        +body+f"\n#print {ns}.{h}\n#print {name}\n#print axioms {name}\n")
    print(tag,'bytes',len(source.encode()),'rank',rank,flush=True)
    if not pilot:
        assert len(source.encode())<=524288
        testdir=work/'redchecks'
        testdir.mkdir(exist_ok=True)
        (testdir/(j['target']+'.lean')).write_text(source,'utf8',newline='\n')
    (work/(tag+'.lean')).write_text(local,'utf8',newline='\n')

if __name__=='__main__':
    for k in sys.argv[2:]:
        construct(k,sys.argv[1]=='pilot',2 if k=='x169822' else 0,750 if k=='x169822' else 420)
