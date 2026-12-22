import Catalogue217

namespace W217

def flip (c : Nat → Bool) (i : Nat) := c (216-i)

theorem flipRed {c : Nat → Bool} (h : NoRedTriples c) : NoRedTriples (flip c) := by
  intro a d hd bound t
  unfold board at bound
  apply h (216-(a+2*d)) d hd (by unfold board; omega)
  unfold flip at t
  rw [show 216-(a+2*d)+d = 216-(a+d) by omega,
      show 216-(a+2*d)+2*d = 216-a by omega]
  exact ⟨t.2.2, t.2.1, t.1⟩

theorem flipBlue {c : Nat → Bool} (h : NoBlueRuns c) : NoBlueRuns (flip c) := by
  intro a d hd bound
  unfold board at bound
  obtain ⟨t, ht⟩ := h (216-(a+14*d)) d hd (by unfold board; omega)
  refine ⟨⟨14-t.val, by omega⟩, ?_⟩
  change c (216-(a+(14-t.val)*d)) = true
  have hle := Nat.mul_le_mul_right d (show t.val ≤ 14 by omega)
  rw [Nat.sub_mul, show 216-(a+(14*d-t.val*d)) = 216-(a+14*d)+t.val*d by omega]
  exact ht

def initial : State := ⟨(1 <<< 217)-1,0,0,0,0⟩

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

theorem startD0 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h108 : c 108 = false) (h109 : c 109 = false) :
    Compatible (choose (⟨0x1ffffffffffffffffffffffffffcfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) c :=
  (choose_compatible (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 109) h109) hr (p := 107) ⟨by decide,h107⟩)

theorem startD00 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h110 : c 110 = false) :
    Compatible (choose (⟨0x1ffffffffffffffffffffffffff87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 110) h110) hr (p := 106) ⟨by decide,h106⟩)

theorem startD000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h111 : c 111 = false) :
    Compatible (choose (⟨0x1ffffffffffffffffffffffffff03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩)

theorem startD0000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h104 : c 104 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (⟨0x1fffffffffffffffffffffffffe01ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 112) h112) hr (p := 104) ⟨by decide,h104⟩)

theorem startE00000 (c : Nat → Bool) (_hr : NoRedTriples c)
    (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (⟨0x1fffffffffffffffffffffffffe00ffffffffffffffffffffffffff,0,0,0,0⟩ : State) c :=
  (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 104) h104) (i := 112) h112)

theorem startE00001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h104 : c 104 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (⟨0x1ffffffffffffffffffffffffff01ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 112) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) hr (p := 104) ⟨by decide,h104⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem startD0001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h111 : c 111 = true) (h104 : c 104 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe83ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 105) 111) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 112) h112) hr (p := 104) ⟨by decide,h104⟩) hr (p := 105) ⟨by decide,h105⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem startE00010 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h111 : c 111 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x1fffffffffffffffffffffffffe82ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 111) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 104) h104) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem startE00011 (c : Nat → Bool) (hr : NoRedTriples c)
    (h105 : c 105 = true) (h111 : c 111 = true) (h104 : c 104 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) :
    Compatible (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff83ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 105) 111) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) hr (p := 104) ⟨by decide,h104⟩) hr (p := 105) ⟨by decide,h105⟩) hr (p := 111) ⟨by decide,h111⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem startD001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h110 : c 110 = true) (h105 : c 105 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff47ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 110) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem startD0010 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h110 : c 110 = true) (h104 : c 104 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe45ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 106) 110) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 105) h105) (i := 111) h111) (i := 112) h112) hr (p := 104) ⟨by decide,h104⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem startE00100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h110 : c 110 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x1fffffffffffffffffffffffffe44ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 110) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 105) h105) (i := 111) h111) (i := 104) h104) (i := 112) h112) hr (p := 106) ⟨by decide,h106⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem startE00101 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h110 : c 110 = true) (h104 : c 104 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h105 : c 105 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff45ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 106) 110) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 105) h105) (i := 111) h111) hr (p := 104) ⟨by decide,h104⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 110) ⟨by decide,h110⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem startE00110 (c : Nat → Bool) (hr : NoRedTriples c)
    (h106 : c 106 = true) (h110 : c 110 = true) (h105 : c 105 = true) (h111 : c 111 = true) (h108 : c 108 = false) (h107 : c 107 = false) (h109 : c 109 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (choose (⟨0x1fffffffffffffffffffffffffec6ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 110) 111) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 107) h107) (i := 109) h109) (i := 104) h104) (i := 112) h112) hr (p := 105) ⟨by decide,h105⟩) hr (p := 106) ⟨by decide,h106⟩) hr (p := 110) ⟨by decide,h110⟩) hr (p := 111) ⟨by decide,h111⟩)

theorem startD01 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h109 : c 109 = true) (h106 : c 106 = true) (h108 : c 108 = false) (h110 : c 110 = false) :
    Compatible (choose (choose (choose (⟨0x1ffffffffffffffffffffffffffafffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 109) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 110) h110) hr (p := 106) ⟨by decide,h106⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem startD0100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h109 : c 109 = true) (h104 : c 104 = true) (h108 : c 108 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe29ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 107) 109) c :=
  (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 112) h112) hr (p := 104) ⟨by decide,h104⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem startE01000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h109 : c 109 = true) (h108 : c 108 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x1fffffffffffffffffffffffffe28ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 109) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 104) h104) (i := 112) h112) hr (p := 107) ⟨by decide,h107⟩) hr (p := 109) ⟨by decide,h109⟩)

theorem startE01001 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h109 : c 109 = true) (h104 : c 104 = true) (h112 : c 112 = true) (h108 : c 108 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff29ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 107) 109) 112) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) hr (p := 104) ⟨by decide,h104⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 109) ⟨by decide,h109⟩) hr (p := 112) ⟨by decide,h112⟩)

theorem startE01100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h107 : c 107 = true) (h109 : c 109 = true) (h106 : c 106 = true) (h110 : c 110 = true) (h108 : c 108 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe6cffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 109) 110) c :=
  (choose_compatible (choose_compatible (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 108) h108) (i := 105) h105) (i := 111) h111) (i := 104) h104) (i := 112) h112) hr (p := 106) ⟨by decide,h106⟩) hr (p := 107) ⟨by decide,h107⟩) hr (p := 109) ⟨by decide,h109⟩) hr (p := 110) ⟨by decide,h110⟩)

theorem startD1 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h107 : c 107 = true) (h109 : c 109 = false) :
    Compatible (choose (choose (⟨0x1ffffffffffffffffffffffffffdfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 108) c :=
  (choose_compatible (choose_compatible (restrictBlue (allPossible c) (i := 109) h109) hr (p := 107) ⟨by decide,h107⟩) hr (p := 108) ⟨by decide,h108⟩)

theorem startD10 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h106 : c 106 = true) (h107 : c 107 = false) (h109 : c 109 = false) (h110 : c 110 = false) :
    Compatible (choose (choose (⟨0x1ffffffffffffffffffffffffff97ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 109) h109) (i := 110) h110) hr (p := 106) ⟨by decide,h106⟩) hr (p := 108) ⟨by decide,h108⟩)

theorem startD100 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h105 : c 105 = true) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h111 : c 111 = false) :
    Compatible (choose (choose (⟨0x1ffffffffffffffffffffffffff13ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 111) h111) hr (p := 105) ⟨by decide,h105⟩) hr (p := 108) ⟨by decide,h108⟩)

theorem startD1000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h104 : c 104 = true) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h112 : c 112 = false) :
    Compatible (choose (choose (⟨0x1fffffffffffffffffffffffffe11ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 108) c :=
  (choose_compatible (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 112) h112) hr (p := 104) ⟨by decide,h104⟩) hr (p := 108) ⟨by decide,h108⟩)

theorem startE10000 (c : Nat → Bool) (hr : NoRedTriples c)
    (h108 : c 108 = true) (h107 : c 107 = false) (h109 : c 109 = false) (h106 : c 106 = false) (h110 : c 110 = false) (h105 : c 105 = false) (h111 : c 111 = false) (h104 : c 104 = false) (h112 : c 112 = false) :
    Compatible (choose (⟨0x1fffffffffffffffffffffffffe10ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108) c :=
  (choose_compatible (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (restrictBlue (allPossible c) (i := 107) h107) (i := 109) h109) (i := 106) h106) (i := 110) h110) (i := 105) h105) (i := 111) h111) (i := 104) h104) (i := 112) h112) hr (p := 108) ⟨by decide,h108⟩)

set_option maxHeartbeats 4000000 in
theorem coverage
    (seenD0 : Accounted catalogue (choose (⟨0x1ffffffffffffffffffffffffffcfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107))
    (seenD00 : Accounted catalogue (choose (⟨0x1ffffffffffffffffffffffffff87ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106))
    (seenD000 : Accounted catalogue (choose (⟨0x1ffffffffffffffffffffffffff03ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105))
    (seenD0000 : Accounted catalogue (choose (⟨0x1fffffffffffffffffffffffffe01ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104))
    (seenE00000 : Accounted catalogue (⟨0x1fffffffffffffffffffffffffe00ffffffffffffffffffffffffff,0,0,0,0⟩ : State))
    (seenE00001 : Accounted catalogue (choose (choose (⟨0x1ffffffffffffffffffffffffff01ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 112))
    (seenD0001 : Accounted catalogue (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe83ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 105) 111))
    (seenE00010 : Accounted catalogue (choose (choose (⟨0x1fffffffffffffffffffffffffe82ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 111))
    (seenE00011 : Accounted catalogue (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff83ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 105) 111) 112))
    (seenD001 : Accounted catalogue (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff47ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 110))
    (seenD0010 : Accounted catalogue (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe45ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 106) 110))
    (seenE00100 : Accounted catalogue (choose (choose (⟨0x1fffffffffffffffffffffffffe44ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 110))
    (seenE00101 : Accounted catalogue (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff45ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 106) 110) 112))
    (seenE00110 : Accounted catalogue (choose (choose (choose (choose (⟨0x1fffffffffffffffffffffffffec6ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 106) 110) 111))
    (seenD01 : Accounted catalogue (choose (choose (choose (⟨0x1ffffffffffffffffffffffffffafffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 109))
    (seenD0100 : Accounted catalogue (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe29ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 107) 109))
    (seenE01000 : Accounted catalogue (choose (choose (⟨0x1fffffffffffffffffffffffffe28ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 109))
    (seenE01001 : Accounted catalogue (choose (choose (choose (choose (⟨0x1ffffffffffffffffffffffffff29ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 107) 109) 112))
    (seenE01100 : Accounted catalogue (choose (choose (choose (choose (⟨0x1fffffffffffffffffffffffffe6cffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 107) 109) 110))
    (seenD1 : Accounted catalogue (choose (choose (⟨0x1ffffffffffffffffffffffffffdfffffffffffffffffffffffffff,0,0,0,0⟩ : State) 107) 108))
    (seenD10 : Accounted catalogue (choose (choose (⟨0x1ffffffffffffffffffffffffff97ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 106) 108))
    (seenD100 : Accounted catalogue (choose (choose (⟨0x1ffffffffffffffffffffffffff13ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 105) 108))
    (seenD1000 : Accounted catalogue (choose (choose (⟨0x1fffffffffffffffffffffffffe11ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 104) 108))
    (seenE10000 : Accounted catalogue (choose (⟨0x1fffffffffffffffffffffffffe10ffffffffffffffffffffffffff,0,0,0,0⟩ : State) 108))
    (c : Nat → Bool) (hr : NoRedTriples c) (hb : NoBlueRuns c) :
    Listed catalogue c ∨ Listed catalogue (flip c) := by
  cases h108 : c 108
  · cases h107 : c 107 <;> cases h109 : c 109
    · cases h106 : c 106 <;> cases h110 : c 110
      · cases h105 : c 105 <;> cases h111 : c 111
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE00000 c hr hb (startE00000 c hr h108 h107 h109 h106 h110 h105 h111 h104 h112))
          · exact Or.inr (seenD0000 (flip c) (flipRed hr) (flipBlue hb) (startD0000 (flip c) (flipRed hr) h112 h108 h109 h107 h110 h106 h111 h105 h104))
          · exact Or.inl (seenD0000 c hr hb (startD0000 c hr h104 h108 h107 h109 h106 h110 h105 h111 h112))
          · exact Or.inl (seenE00001 c hr hb (startE00001 c hr h104 h112 h108 h107 h109 h106 h110 h105 h111))
        · exact Or.inr (seenD000 (flip c) (flipRed hr) (flipBlue hb) (startD000 (flip c) (flipRed hr) h111 h108 h109 h107 h110 h106 h105))
        · exact Or.inl (seenD000 c hr hb (startD000 c hr h105 h108 h107 h109 h106 h110 h111))
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE00010 c hr hb (startE00010 c hr h105 h111 h108 h107 h109 h106 h110 h104 h112))
          · exact Or.inr (seenD0001 (flip c) (flipRed hr) (flipBlue hb) (startD0001 (flip c) (flipRed hr) h111 h105 h112 h108 h109 h107 h110 h106 h104))
          · exact Or.inl (seenD0001 c hr hb (startD0001 c hr h105 h111 h104 h108 h107 h109 h106 h110 h112))
          · exact Or.inl (seenE00011 c hr hb (startE00011 c hr h105 h111 h104 h112 h108 h107 h109 h106 h110))
      · exact Or.inr (seenD00 (flip c) (flipRed hr) (flipBlue hb) (startD00 (flip c) (flipRed hr) h110 h108 h109 h107 h106))
      · exact Or.inl (seenD00 c hr hb (startD00 c hr h106 h108 h107 h109 h110))
      · cases h105 : c 105 <;> cases h111 : c 111
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE00100 c hr hb (startE00100 c hr h106 h110 h108 h107 h109 h105 h111 h104 h112))
          · exact Or.inr (seenD0010 (flip c) (flipRed hr) (flipBlue hb) (startD0010 (flip c) (flipRed hr) h110 h106 h112 h108 h109 h107 h111 h105 h104))
          · exact Or.inl (seenD0010 c hr hb (startD0010 c hr h106 h110 h104 h108 h107 h109 h105 h111 h112))
          · exact Or.inl (seenE00101 c hr hb (startE00101 c hr h106 h110 h104 h112 h108 h107 h109 h105 h111))
        · exact Or.inr (seenD001 (flip c) (flipRed hr) (flipBlue hb) (startD001 (flip c) (flipRed hr) h110 h106 h111 h108 h109 h107 h105))
        · exact Or.inl (seenD001 c hr hb (startD001 c hr h106 h110 h105 h108 h107 h109 h111))
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE00110 c hr hb (startE00110 c hr h106 h110 h105 h111 h108 h107 h109 h104 h112))
          · exact False.elim (hr 110 1 (by decide) (by decide) ⟨h110,h111,h112⟩)
          · exact False.elim (hr 104 1 (by decide) (by decide) ⟨h104,h105,h106⟩)
          · exact False.elim (hr 104 1 (by decide) (by decide) ⟨h104,h105,h106⟩)
    · exact Or.inr (seenD0 (flip c) (flipRed hr) (flipBlue hb) (startD0 (flip c) (flipRed hr) h109 h108 h107))
    · exact Or.inl (seenD0 c hr hb (startD0 c hr h107 h108 h109))
    · cases h106 : c 106 <;> cases h110 : c 110
      · cases h105 : c 105 <;> cases h111 : c 111
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE01000 c hr hb (startE01000 c hr h107 h109 h108 h106 h110 h105 h111 h104 h112))
          · exact Or.inr (seenD0100 (flip c) (flipRed hr) (flipBlue hb) (startD0100 (flip c) (flipRed hr) h109 h107 h112 h108 h110 h106 h111 h105 h104))
          · exact Or.inl (seenD0100 c hr hb (startD0100 c hr h107 h109 h104 h108 h106 h110 h105 h111 h112))
          · exact Or.inl (seenE01001 c hr hb (startE01001 c hr h107 h109 h104 h112 h108 h106 h110 h105 h111))
        · exact False.elim (hr 107 2 (by decide) (by decide) ⟨h107,h109,h111⟩)
        · exact False.elim (hr 105 2 (by decide) (by decide) ⟨h105,h107,h109⟩)
        · exact False.elim (hr 105 2 (by decide) (by decide) ⟨h105,h107,h109⟩)
      · exact Or.inr (seenD01 (flip c) (flipRed hr) (flipBlue hb) (startD01 (flip c) (flipRed hr) h109 h107 h110 h108 h106))
      · exact Or.inl (seenD01 c hr hb (startD01 c hr h107 h109 h106 h108 h110))
      · cases h105 : c 105 <;> cases h111 : c 111
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE01100 c hr hb (startE01100 c hr h107 h109 h106 h110 h108 h105 h111 h104 h112))
          · exact False.elim (hr 106 3 (by decide) (by decide) ⟨h106,h109,h112⟩)
          · exact False.elim (hr 104 3 (by decide) (by decide) ⟨h104,h107,h110⟩)
          · exact False.elim (hr 104 3 (by decide) (by decide) ⟨h104,h107,h110⟩)
        · exact False.elim (hr 107 2 (by decide) (by decide) ⟨h107,h109,h111⟩)
        · exact False.elim (hr 105 1 (by decide) (by decide) ⟨h105,h106,h107⟩)
        · exact False.elim (hr 105 1 (by decide) (by decide) ⟨h105,h106,h107⟩)
  · cases h107 : c 107 <;> cases h109 : c 109
    · cases h106 : c 106 <;> cases h110 : c 110
      · cases h105 : c 105 <;> cases h111 : c 111
        · cases h104 : c 104 <;> cases h112 : c 112
          · exact Or.inl (seenE10000 c hr hb (startE10000 c hr h108 h107 h109 h106 h110 h105 h111 h104 h112))
          · exact Or.inr (seenD1000 (flip c) (flipRed hr) (flipBlue hb) (startD1000 (flip c) (flipRed hr) h108 h112 h109 h107 h110 h106 h111 h105 h104))
          · exact Or.inl (seenD1000 c hr hb (startD1000 c hr h108 h104 h107 h109 h106 h110 h105 h111 h112))
          · exact False.elim (hr 104 4 (by decide) (by decide) ⟨h104,h108,h112⟩)
        · exact Or.inr (seenD100 (flip c) (flipRed hr) (flipBlue hb) (startD100 (flip c) (flipRed hr) h108 h111 h109 h107 h110 h106 h105))
        · exact Or.inl (seenD100 c hr hb (startD100 c hr h108 h105 h107 h109 h106 h110 h111))
        · exact False.elim (hr 105 3 (by decide) (by decide) ⟨h105,h108,h111⟩)
      · exact Or.inr (seenD10 (flip c) (flipRed hr) (flipBlue hb) (startD10 (flip c) (flipRed hr) h108 h110 h109 h107 h106))
      · exact Or.inl (seenD10 c hr hb (startD10 c hr h108 h106 h107 h109 h110))
      · exact False.elim (hr 106 2 (by decide) (by decide) ⟨h106,h108,h110⟩)
    · exact Or.inr (seenD1 (flip c) (flipRed hr) (flipBlue hb) (startD1 (flip c) (flipRed hr) h108 h109 h107))
    · exact Or.inl (seenD1 c hr hb (startD1 c hr h108 h107 h109))
    · exact False.elim (hr 107 1 (by decide) (by decide) ⟨h107,h108,h109⟩)

#print coverage
#print axioms coverage
end W217
