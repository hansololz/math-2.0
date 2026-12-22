import Kernel218

/-! Independent test vectors for the hint interpreter. The main theorem
does not assume any of these results. Each vector is checked by reduction. -/
namespace W218.Tests

def st (mask : Nat) : State := ⟨mask,0,0,0,0⟩
def rowHint (a d p tail : Nat) : Nat := p + (d <<< 8) + (a <<< 12) + (tail <<< 20)
def splitHint (p tail : Nat) : Nat := p + (tail <<< 12)

-- An all-blue interval of length 15 gives a contradiction.
theorem empty : walk (st 0) 1 (rowHint 0 1 255 1) = 1 := by decide +kernel
-- At difference 15 the last legal start is 7, and the last position 217.
theorem last : walk (st 0) 1 (rowHint 7 15 255 1) = 1 := by decide +kernel
theorem beyond : walk (st 0) 1 (rowHint 8 15 255 1) = 0 := by decide +kernel
-- Bad hints cannot authorize deleting a candidate that may be red.
theorem incomplete : walk (st 3) 1 (rowHint 0 1 0 1) = 0 := by decide +kernel
theorem wrongSingleton :
    walk (st 2) 2 (rowHint 0 1 0 (rowHint 2 1 255 1)) = 0 := by decide +kernel
theorem singleton :
    walk (st 2) 2 (rowHint 0 1 1 (rowHint 2 1 255 1)) = 1 := by decide +kernel
theorem fuel :
    walk (st 2) 1 (rowHint 0 1 1 (rowHint 2 1 255 1)) = 0 := by decide +kernel

-- Splitting on position 1 needs a valid contradiction on both sides.
theorem twoBranches :
    walk (st 2) 2 (splitHint 1 (rowHint 2 1 255 (rowHint 0 1 255 1))) = 1 := by decide +kernel
theorem missingBlue :
    walk (st 2) 2 (splitHint 1 (rowHint 2 1 255 1)) = 0 := by decide +kernel
theorem missedRed :
    walk (st 2) 2 (splitHint 1 (rowHint 0 1 255 (rowHint 2 1 255 1))) = 0 := by decide +kernel

-- The selected points eliminate each of the three possible partners.
theorem avoidPartners :
    let s := choose (choose (st ((1 <<< 218)-1)) 10) 14
    s.candidates.testBit 6 = false ∧ s.candidates.testBit 12 = false ∧
    s.candidates.testBit 18 = false ∧ s.candidates.testBit 10 = true ∧
    s.candidates.testBit 14 = true ∧ s.candidates.testBit 13 = true := by decide +kernel

#print axioms twoBranches
#print axioms wrongSingleton
#print axioms avoidPartners
end W218.Tests
