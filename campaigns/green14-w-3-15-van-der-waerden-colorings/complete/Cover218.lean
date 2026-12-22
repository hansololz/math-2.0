import Kernel218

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

theorem stateL (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = false) :
    Compatible (choose (⟨0x3ffffffffffffffffffffffffffdfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108) c :=
  (choose_compatible (restrictBlue (allPossible c) (i := 109) h109) hr (p := 108) ⟨by decide,h108⟩)

theorem stateL10 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = true) (h106 : c 106 = true) (h107 : c 107 = false) (h110 : c 110 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff37ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108) 109) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 110) h110) (i := 111) h111) hr (p := 106) ⟨by decide,h106⟩) hr (p := 108) ⟨by decide,h108⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem stateT1010 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = true) (h106 : c 106 = true) (h111 : c 111 = true) (h107 : c 107 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (choose (⟨0x3fffffffffffffffffffffffffeb5ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108) 109) 111) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 110) h110) (i := 105) h105) (i := 112) h112) hr (p := 106) ⟨by decide,h106⟩) hr (p := 108) ⟨by decide,h108⟩) hr (p := 109) ⟨by decide,h109⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem stateL100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = true) (h105 : c 105 = true) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe33ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108) 109) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩) hr (p := 108) ⟨by decide,h108⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem stateT1001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = true) (h105 : c 105 = true) (h112 : c 112 = true) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff33ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108) 109) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩) hr (p := 108) ⟨by decide,h108⟩) hr (p := 109) ⟨by decide,h109⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem stateT1000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h109 : c 109 = true) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x3fffffffffffffffffffffffffe31ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108) 109) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) (i := 105) h105) (i := 112) h112) hr (p := 108) ⟨by decide,h108⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem stateL0 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h110 : c 110 = false) :
    Compatible (choose (⟨0x3ffffffffffffffffffffffffff8fffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 110) h110) hr (p := 107) ⟨by decide,h107⟩)

theorem stateL01 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h110 : c 110 = true) (h106 : c 106 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff4fffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 110) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 111) h111) hr (p := 106) ⟨by decide,h106⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem stateT0110 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h110 : c 110 = true) (h106 : c 106 = true) (h111 : c 111 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (choose (⟨0x3fffffffffffffffffffffffffecdffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 110) 111) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 105) h105) (i := 112) h112) hr (p := 106) ⟨by decide,h106⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 110) ⟨by decide,h110⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem stateL010 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h110 : c 110 = true) (h105 : c 105 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe4bffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 107) 110) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 106) h106) (i := 111) h111) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem stateT0101 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h110 : c 110 = true) (h105 : c 105 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff4bffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 107) 110) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 106) h106) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 110) ⟨by decide,h110⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem stateT0100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h110 : c 110 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x3fffffffffffffffffffffffffe49ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 110) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 106) h106) (i := 111) h111) (i := 105) h105) (i := 112) h112) hr (p := 107) ⟨by decide,h107⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem stateL00 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h111 : c 111 = false) :
    Compatible (choose (⟨0x3ffffffffffffffffffffffffff07ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 111) h111) hr (p := 106) ⟨by decide,h106⟩)

theorem stateL001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h111 : c 111 = true) (h105 : c 105 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 111) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem stateT0011 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h111 : c 111 = true) (h105 : c 105 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) :
    Compatible (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 111) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) hr (p := 105) ⟨by decide,h105⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 111) ⟨by decide,h111⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem stateT0010 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h111 : c 111 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x3fffffffffffffffffffffffffe85ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 111) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 105) h105) (i := 112) h112) hr (p := 106) ⟨by decide,h106⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem stateL000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (⟨0x3fffffffffffffffffffffffffe03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩)

theorem stateT0001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (⟨0x3ffffffffffffffffffffffffff03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 112) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem stateT0000 (c : Nat → Bool) (_hr : NoRedTriples c)
    (h108 : c 108 = false) (h109 : c 109 = false) (h107 : c 107 = false) (h110 : c 110 = false) (h106 : c 106 = false) (h111 : c 111 = false) (h105 : c 105 = false) (h112 : c 112 = false) :
    Compatible (⟨0x3fffffffffffffffffffffffffe01ffffffffffffffffffffffffff,0,0,0,0⟩ : State) c :=
  (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) (i := 107) h107) (i := 110) h110) (i := 106) h106) (i := 111) h111) (i := 105) h105) (i := 112) h112)

set_option maxHeartbeats 3000000 in
theorem coverage
    (closedL : Closed (choose (⟨0x3ffffffffffffffffffffffffffdfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108))
    (closedL10 : Closed (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff37ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108) 109))
    (closedT1010 : Closed (choose (choose (choose (choose (⟨0x3fffffffffffffffffffffffffeb5ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108) 109) 111))
    (closedL100 : Closed (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe33ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108) 109))
    (closedT1001 : Closed (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff33ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108) 109) 112))
    (closedT1000 : Closed (choose (choose (⟨0x3fffffffffffffffffffffffffe31ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108) 109))
    (closedL0 : Closed (choose (⟨0x3ffffffffffffffffffffffffff8fffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107))
    (closedL01 : Closed (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff4fffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 110))
    (closedT0110 : Closed (choose (choose (choose (choose (⟨0x3fffffffffffffffffffffffffecdffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 110) 111))
    (closedL010 : Closed (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe4bffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 107) 110))
    (closedT0101 : Closed (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff4bffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 107) 110) 112))
    (closedT0100 : Closed (choose (choose (⟨0x3fffffffffffffffffffffffffe49ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 110))
    (closedL00 : Closed (choose (⟨0x3ffffffffffffffffffffffffff07ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106))
    (closedL001 : Closed (choose (choose (choose (⟨0x3fffffffffffffffffffffffffe87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 111))
    (closedT0011 : Closed (choose (choose (choose (choose (⟨0x3ffffffffffffffffffffffffff87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 111) 112))
    (closedT0010 : Closed (choose (choose (⟨0x3fffffffffffffffffffffffffe85ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 111))
    (closedL000 : Closed (choose (⟨0x3fffffffffffffffffffffffffe03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105))
    (closedT0001 : Closed (choose (choose (⟨0x3ffffffffffffffffffffffffff03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 112))
    (closedT0000 : Closed (⟨0x3fffffffffffffffffffffffffe01ffffffffffffffffffffffffff,0,0,0,0⟩ : State))
    (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) : False := by
  cases h108 : c 108 <;> cases h109 : c 109
  · cases h107 : c 107 <;> cases h110 : c 110
    · cases h106 : c 106 <;> cases h111 : c 111
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT0000 c hr hb (stateT0000 c hr h108 h109 h107 h110 h106 h111 h105 h112)
        · exact closedL000 (flip c) (flipRed hr) (flipBlue hb) (stateL000 (flip c) (flipRed hr) h112 h109 h108 h110 h107 h111 h106 h105)
        · exact closedL000 c hr hb (stateL000 c hr h105 h108 h109 h107 h110 h106 h111 h112)
        · exact closedT0001 c hr hb (stateT0001 c hr h105 h112 h108 h109 h107 h110 h106 h111)
      · exact closedL00 (flip c) (flipRed hr) (flipBlue hb) (stateL00 (flip c) (flipRed hr) h111 h109 h108 h110 h107 h106)
      · exact closedL00 c hr hb (stateL00 c hr h106 h108 h109 h107 h110 h111)
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT0010 c hr hb (stateT0010 c hr h106 h111 h108 h109 h107 h110 h105 h112)
        · exact closedL001 (flip c) (flipRed hr) (flipBlue hb) (stateL001 (flip c) (flipRed hr) h111 h106 h112 h109 h108 h110 h107 h105)
        · exact closedL001 c hr hb (stateL001 c hr h106 h111 h105 h108 h109 h107 h110 h112)
        · exact closedT0011 c hr hb (stateT0011 c hr h106 h111 h105 h112 h108 h109 h107 h110)
    · exact closedL0 (flip c) (flipRed hr) (flipBlue hb) (stateL0 (flip c) (flipRed hr) h110 h109 h108 h107)
    · exact closedL0 c hr hb (stateL0 c hr h107 h108 h109 h110)
    · cases h106 : c 106 <;> cases h111 : c 111
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT0100 c hr hb (stateT0100 c hr h107 h110 h108 h109 h106 h111 h105 h112)
        · exact closedL010 (flip c) (flipRed hr) (flipBlue hb) (stateL010 (flip c) (flipRed hr) h110 h107 h112 h109 h108 h111 h106 h105)
        · exact closedL010 c hr hb (stateL010 c hr h107 h110 h105 h108 h109 h106 h111 h112)
        · exact closedT0101 c hr hb (stateT0101 c hr h107 h110 h105 h112 h108 h109 h106 h111)
      · exact closedL01 (flip c) (flipRed hr) (flipBlue hb) (stateL01 (flip c) (flipRed hr) h110 h107 h111 h109 h108 h106)
      · exact closedL01 c hr hb (stateL01 c hr h107 h110 h106 h108 h109 h111)
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT0110 c hr hb (stateT0110 c hr h107 h110 h106 h111 h108 h109 h105 h112)
        · exact hr 110 1 (by decide) (by decide) ⟨h110,h111,h112⟩
        · exact hr 105 1 (by decide) (by decide) ⟨h105,h106,h107⟩
        · exact hr 105 1 (by decide) (by decide) ⟨h105,h106,h107⟩
  · exact closedL (flip c) (flipRed hr) (flipBlue hb) (stateL (flip c) (flipRed hr) h109 h108)
  · exact closedL c hr hb (stateL c hr h108 h109)
  · cases h107 : c 107 <;> cases h110 : c 110
    · cases h106 : c 106 <;> cases h111 : c 111
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT1000 c hr hb (stateT1000 c hr h108 h109 h107 h110 h106 h111 h105 h112)
        · exact closedL100 (flip c) (flipRed hr) (flipBlue hb) (stateL100 (flip c) (flipRed hr) h109 h108 h112 h110 h107 h111 h106 h105)
        · exact closedL100 c hr hb (stateL100 c hr h108 h109 h105 h107 h110 h106 h111 h112)
        · exact closedT1001 c hr hb (stateT1001 c hr h108 h109 h105 h112 h107 h110 h106 h111)
      · exact closedL10 (flip c) (flipRed hr) (flipBlue hb) (stateL10 (flip c) (flipRed hr) h109 h108 h111 h110 h107 h106)
      · exact closedL10 c hr hb (stateL10 c hr h108 h109 h106 h107 h110 h111)
      · cases h105 : c 105 <;> cases h112 : c 112
        · exact closedT1010 c hr hb (stateT1010 c hr h108 h109 h106 h111 h107 h110 h105 h112)
        · exact hr 106 3 (by decide) (by decide) ⟨h106,h109,h112⟩
        · exact hr 105 3 (by decide) (by decide) ⟨h105,h108,h111⟩
        · exact hr 105 3 (by decide) (by decide) ⟨h105,h108,h111⟩
    · exact hr 108 1 (by decide) (by decide) ⟨h108,h109,h110⟩
    · exact hr 107 1 (by decide) (by decide) ⟨h107,h108,h109⟩
    · exact hr 107 1 (by decide) (by decide) ⟨h107,h108,h109⟩

#print coverage
#print axioms coverage
end W218
