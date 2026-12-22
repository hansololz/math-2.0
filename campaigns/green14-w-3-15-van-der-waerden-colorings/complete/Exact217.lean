import Witness217
import Classified217

namespace W217

/-- On 0 through 216 the avoiding colorings are exactly the indicated
coloring and its reflection. The two are distinct by W217.distinct. -/
theorem exactly_two (c : Nat → Bool) :
    (NoRedTriples c ∧ NoBlueRuns c) ↔
      SamePrefix c representative ∨ SamePrefix c (flip representative) :=
  characterize classified c

#print exactly_two
#print axioms exactly_two
end W217
