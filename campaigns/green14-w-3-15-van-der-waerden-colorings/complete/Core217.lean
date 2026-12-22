import Init

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/proofs/Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4.lean
-- Prior credit: @cole-dexter and @Genbox (Apache-2.0). Modified checker with explicit row witnesses for the prefix of length 217.
/-!
A state overapproximates the possible red positions on 0,...,216.
Evidence of an existing red point also excludes red partners which would
complete a three-term progression. To refute a state we may split on a
color or give a fifteen-term progression with zero or one possible red
position. Hints are consumed least-significant bits first.

The low eight bits give a position and the next four give a difference.
Difference zero asks for a split, with the red subtree first. Otherwise
the next eight bits name a start. We check the progression bound and its
intersection with the state. An empty row is a contradiction and a
singleton forces its position red. A successful run consumes the stream
and returns the sentinel 1. The proof of soundness is independent of how the search chose its hints.
-/
namespace W217

def board : Nat := 217
def stride : Nat := 1

def point (p : Nat) : Nat := 1 <<< (stride * p)

structure State where
  candidates : Nat
  reflected : Nat
  doubled : Nat
  evenHalf : Nat
  oddHalf : Nat

def erase (s : State) (p : Nat) : State :=
  {s with candidates := s.candidates ^^^ (s.candidates &&& point p)}

def avoid (s : State) (p : Nat) : Nat :=
  ((s.reflected <<< (2*stride*p)) >>> (stride*(board-1))) |||
    (s.doubled >>> (stride*p)) |||
    ((if p%2=0 then s.evenHalf else s.oddHalf) <<< (stride*((p+1)/2)))

def choose (s : State) (p : Nat) : State :=
  let q := point p
  let unavailable := avoid s p
  ⟨(s.candidates ^^^ (s.candidates &&& unavailable)) ||| q,
   s.reflected ||| point (board-1-p),
   s.doubled ||| point (2*p),
   if p%2=0 then s.evenHalf ||| point (p/2) else s.evenHalf,
   if p%2=1 then s.oddHalf ||| point (p/2) else s.oddHalf⟩


def lineMasks : Nat := 0x100020004000800100020004000800100020004000800100020004000010004001000400100040010004001000400100040010004001000000001000800400200100080040020010008004002001000800400000000000100100100100100100100100100100100100100100100000000000000010020040080100200400801002004008010020040000000000000000001004010040100401004010040100401004010000000000000000000000100804020100804020100804020100804000000000000000000000000010101010101010101010101010101000000000000000000000000000001020408102040810204081020400000000000000000000000000000000104104104104104104104100000000000000000000000000000000000010842108421084210840000000000000000000000000000000000000001111111111111110000000000000000000000000000000000000000000124924924924000000000000000000000000000000000000000000000015555555000000000000000000000000000000000000000000000000001fffc000000000000000000000000000000000000000000000000000000

def baseMask (d : Nat) : Nat :=
  Nat.land (Nat.shiftRight lineMasks (Nat.mul 218 d)) 0x3ffffffffffffffffffffffffffffffffffffffffffffffffffffff

def progression (a d : Nat) : Nat := Nat.shiftLeft (baseMask d) (stride*a)

def remaining (s : State) (a d : Nat) : Nat :=
  Nat.land s.candidates (progression a d)

def HasRed (c : Nat → Bool) (p : Nat) : Prop := p < board ∧ c p = true

def NoRedTriples (c : Nat → Bool) : Prop :=
  ∀ a d : Nat, 0 < d → a + 2*d < board →
    ¬(c a = true ∧ c (a+d) = true ∧ c (a+2*d) = true)

def NoBlueRuns (c : Nat → Bool) : Prop :=
  ∀ a d : Nat, 0 < d → a+14*d < board → ∃ t : Fin 15, c (a+t.val*d) = true

theorem no_red_middle {c : Nat → Bool} (h : NoRedTriples c)
    {p q r : Nat} (hp : HasRed c p) (hq : HasRed c q) (hr : HasRed c r)
    (he : p + q = 2*r) (hne : p ≠ q) : False := by
  rcases (show p < q ∨ q < p by omega) with hlt | hgt
  · have mid : p + (r-p) = r := by omega
    have last : p + 2*(r-p) = q := by omega
    exact h p (r-p) (by omega) (last.symm ▸ hq.1)
      ⟨hp.2, mid.symm ▸ hr.2, last.symm ▸ hq.2⟩
  · have mid : q + (r-q) = r := by omega
    have last : q + 2*(r-q) = p := by omega
    exact h q (r-q) (by omega) (last.symm ▸ hp.1)
      ⟨hq.2, mid.symm ▸ hr.2, last.symm ▸ hp.2⟩
theorem pointBit (p i : Nat) : (point p).testBit i = decide (stride*p = i) := by
  simp [point, Nat.shiftLeft_eq, Nat.testBit_two_pow]

structure Compatible (s : State) (c : Nat → Bool) : Prop where
  possible : ∀ p, HasRed c p → s.candidates.testBit (stride*p) = true
  reflect : ∀ i, s.reflected.testBit i = true →
    ∃ p, HasRed c p ∧ i = stride*(board-1-p)
  double : ∀ i, s.doubled.testBit i = true → ∃ p, HasRed c p ∧ i = stride*(2*p)
  even : ∀ i, s.evenHalf.testBit i = true → ∃ p, HasRed c p ∧ p%2=0 ∧ i = stride*(p/2)
  odd : ∀ i, s.oddHalf.testBit i = true → ∃ p, HasRed c p ∧ p%2=1 ∧ i = stride*(p/2)

theorem avoid_correct {s : State} {c : Nat → Bool} {p q : Nat}
    (valid : Compatible s c) (h : NoRedTriples c)
    (hp : HasRed c p) (hq : HasRed c q) (hne : p ≠ q) :
    (avoid s p).testBit (stride*q) = false := by
  apply Bool.eq_false_iff.mpr
  intro hbad
  simp only [avoid, Nat.testBit_or, Nat.testBit_shiftRight, Nat.testBit_shiftLeft,
    Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hbad
  rcases hbad with (⟨hbound, hmark⟩ | hmark) | ⟨hbound, hmark⟩
  · obtain ⟨r, hr, hidx⟩ := valid.reflect _ hmark
    have hrlt := hr.1
    simp only [board, stride] at hidx hbound hrlt
    exact no_red_middle h hq hr hp (by omega) (by intro he; omega)
  · obtain ⟨r, hr, hidx⟩ := valid.double _ hmark
    simp only [stride] at hidx
    exact no_red_middle h hp hq hr (by omega) hne
  · split at hmark
    · rename_i hpEven
      obtain ⟨r, hr, hrEven, hidx⟩ := valid.even _ hmark
      simp only [stride] at hidx hbound
      exact no_red_middle h hp hr hq (by omega) (by intro he; omega)
    · rename_i hpOdd
      obtain ⟨r, hr, hrOdd, hidx⟩ := valid.odd _ hmark
      simp only [stride] at hidx hbound
      exact no_red_middle h hp hr hq (by omega) (by intro he; omega)

theorem erase_compatible {s : State} {c : Nat → Bool} {p : Nat}
    (valid : Compatible s c) (hp : ¬ HasRed c p) : Compatible (erase s p) c := by
  refine ⟨?_, valid.reflect, valid.double, valid.even, valid.odd⟩
  intro q hq
  have hne : p ≠ q := by intro he; exact hp (he ▸ hq)
  have hd : stride*p ≠ stride*q := by simp [stride]; exact hne
  simp [erase, Nat.testBit_xor, pointBit, valid.possible _ hq, hd]

theorem choose_compatible {s : State} {c : Nat → Bool} {p : Nat}
    (valid : Compatible s c) (h : NoRedTriples c) (hp : HasRed c p) :
    Compatible (choose s p) c := by
  constructor
  · intro q hq
    by_cases he : p = q
    · simp [choose, he, pointBit]
    · simp [choose, Nat.testBit_xor, avoid_correct valid h hp hq he, valid.possible _ hq]
  · intro i hi
    simp only [choose, Nat.testBit_or, pointBit, Bool.or_eq_true, decide_eq_true_eq] at hi
    exact hi.elim (valid.reflect i) (fun he => ⟨p, hp, he.symm⟩)
  · intro i hi
    simp only [choose, Nat.testBit_or, pointBit, Bool.or_eq_true, decide_eq_true_eq] at hi
    exact hi.elim (valid.double i) (fun he => ⟨p, hp, he.symm⟩)
  · intro i hi
    dsimp [choose] at hi
    split at hi
    · rename_i he
      simp only [Nat.testBit_or, Bool.or_eq_true, pointBit, decide_eq_true_eq] at hi
      exact hi.elim (valid.even i) (fun hi' => ⟨p, hp, he, hi'.symm⟩)
    · exact valid.even i hi
  · intro i hi
    dsimp [choose] at hi
    split at hi
    · rename_i he
      simp only [Nat.testBit_or, Bool.or_eq_true, pointBit, decide_eq_true_eq] at hi
      exact hi.elim (valid.odd i) (fun hi' => ⟨p, hp, he, hi'.symm⟩)
    · exact valid.odd i hi

theorem base_hit (d : Fin 16) (hd : 0 < d.val) (t : Fin 15) :
    (baseMask d.val).testBit (stride*(t.val*d.val)) = true := by
  revert d t
  decide +kernel

theorem hits {s : State} {c : Nat → Bool} {a d : Nat}
    (valid : Compatible s c) (h : NoBlueRuns c) (hp : 0 < d)
    (hd : d ≤ 15) (ha : a+14*d < board) :
    ∃ q, HasRed c q ∧ (remaining s a d).testBit (stride*q) = true := by
  obtain ⟨t, ht⟩ := h a d hp ha
  have hb : t.val*d ≤ 14*d := Nat.mul_le_mul_right _ (by omega)
  have hq : HasRed c (a+t.val*d) := ⟨by omega, ht⟩
  refine ⟨_, hq, ?_⟩
  change (s.candidates &&& (baseMask d <<< (stride*a))).testBit (stride*(a+t.val*d)) = true
  simp only [ Nat.testBit_and, valid.possible _ hq,
    true_and, Nat.testBit_shiftLeft, Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · exact Nat.mul_le_mul_left _ (by omega)
  · rw [Nat.mul_add, Nat.add_sub_cancel_left]
    exact base_hit ⟨d, by omega⟩ hp t

def Closed (s : State) : Prop :=
  ∀ c, NoRedTriples c → NoBlueRuns c → Compatible s c → False

def quickPoint (p : Nat) : Nat := Nat.shiftLeft 1 (Nat.mul 1 p)

def quickErase (s : State) (p : Nat) : State :=
  {s with candidates := Nat.xor s.candidates (Nat.land s.candidates (quickPoint p))}

def quickChoose (s : State) (p : Nat) : State :=
  let bit := quickPoint p
  let mirror := Nat.shiftRight (Nat.shiftLeft s.reflected (Nat.mul 2 p)) 216
  let twice := Nat.shiftRight s.doubled (Nat.mul 1 p)
  let half := if p%2=0 then s.evenHalf else s.oddHalf
  let middle := Nat.shiftLeft half (Nat.mul 1 (Nat.div (p+1) 2))
  let banned := Nat.lor (Nat.lor mirror twice) middle
  ⟨Nat.lor (Nat.xor s.candidates (Nat.land s.candidates banned)) bit,
   Nat.lor s.reflected (quickPoint (Nat.sub 216 p)),
   Nat.lor s.doubled (quickPoint (Nat.mul 2 p)),
   if p%2=0 then Nat.lor s.evenHalf (quickPoint (Nat.div p 2)) else s.evenHalf,
   if p%2=1 then Nat.lor s.oddHalf (quickPoint (Nat.div p 2)) else s.oddHalf⟩

theorem quickChoose_eq (s : State) (p : Nat) : quickChoose s p = choose s p := rfl
theorem quickErase_eq (s : State) (p : Nat) : quickErase s p = erase s p := rfl

def pOf (x : Nat) := Nat.land x 255
def dOf (x : Nat) := Nat.land (Nat.shiftRight x 8) 15
def aOf (x : Nat) := Nat.land (Nat.shiftRight x 12) 255

def walk (s : State) : Nat → Nat → Nat
  | 0, _ => 0
  | fuel+1, x =>
    let p := pOf x
    let d := dOf x
    if Nat.beq d 0 then
      match walk (quickChoose s p) fuel (Nat.shiftRight x 12) with
      | 0 => 0
      | y+1 => walk (quickErase s p) fuel (y+1)
    else
      let a := aOf x
      if Nat.ble (Nat.add a (Nat.mul 14 d)) 216 then
        let row := remaining s a d
        if Nat.beq row 0 then Nat.shiftRight x 20
        else if Nat.beq row (quickPoint p) then
          walk (quickChoose s p) fuel (Nat.shiftRight x 20)
        else 0
      else 0



/-- No part of the hint stream is trusted. Zero is the failure return.
A nonzero return means the state cannot be extended to a valid coloring. -/
theorem walk_sound (fuel : Nat) (s : State) (x : Nat)
    (ok : walk s fuel x ≠ 0) : Closed s := by
  intro c hr hb hc
  induction fuel generalizing s x with
  | zero => exact ok rfl
  | succ f ih =>
    rw [walk] at ok
    dsimp only at ok
    by_cases hd : dOf x = 0
    · rw [ite_eq_left (Nat.beq_eq.mpr hd)] at ok
      cases hl : walk (quickChoose s (pOf x)) f (Nat.shiftRight x 12) with
      | zero => rw [hl] at ok; exact ok rfl
      | succ j =>
        by_cases hp : HasRed c (pOf x)
        · apply ih (quickChoose s (pOf x)) (Nat.shiftRight x 12)
          · rw [hl]; exact Nat.succ_ne_zero _
          · rw [quickChoose_eq]; exact choose_compatible hc hr hp
        · rw [hl] at ok
          apply ih (quickErase s (pOf x)) (j+1) ok
          rw [quickErase_eq]
          exact erase_compatible hc hp
    · rw [ite_eq_right (fun e => hd (Nat.beq_eq.mp e))] at ok
      by_cases ha : Nat.add (aOf x) (Nat.mul 14 (dOf x)) ≤ 216
      · rw [ite_eq_left (Nat.ble_eq.mpr ha)] at ok
        change aOf x + 14*dOf x ≤ 216 at ha
        obtain ⟨q,hq,hbit⟩ := hits (a := aOf x) (d := dOf x) hc hb
          (by omega) (by omega) (by unfold board; omega)
        have hn : remaining s (aOf x) (dOf x) ≠ 0 := by
          intro e
          rw [e] at hbit
          simp at hbit
        rw [ite_eq_right (fun e => hn (Nat.beq_eq.mp e))] at ok
        by_cases hs : remaining s (aOf x) (dOf x) = quickPoint (pOf x)
        · rw [ite_eq_left (Nat.beq_eq.mpr hs)] at ok
          rw [hs] at hbit
          change (point (pOf x)).testBit (stride*q) = true at hbit
          rw [pointBit, decide_eq_true_eq] at hbit
          have same : pOf x = q := Nat.eq_of_mul_eq_mul_left (by decide : stride > 0) hbit
          apply ih (quickChoose s (pOf x)) (Nat.shiftRight x 20) ok
          rw [quickChoose_eq, same]
          exact choose_compatible hc hr hq
        · rw [ite_eq_right (fun e => hs (Nat.beq_eq.mp e))] at ok
          exact ok rfl
      · rw [ite_eq_right (fun e => ha (Nat.ble_eq.mp e))] at ok
        exact ok rfl

theorem block {s : State} (x : Nat) (cert : walk s 96 x = 1) : Closed s :=
  walk_sound 96 s x (by rw [cert]; exact Nat.succ_ne_zero _)

theorem fork {s : State} (p : Nat)
    (red : Closed (choose s p)) (blue : Closed (erase s p)) : Closed s := by
  intro c hr hb hc
  by_cases hp : HasRed c p
  · exact red c hr hb (choose_compatible hc hr hp)
  · exact blue c hr hb (erase_compatible hc hp)

#print axioms walk_sound
#print axioms block
#print axioms fork
end W217

#print W217.walk_sound
#print W217.block
#print W217.fork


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
