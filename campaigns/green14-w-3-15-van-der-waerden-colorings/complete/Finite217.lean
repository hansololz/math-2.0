import Count217
import Exact217

namespace W217

/-- There are two avoiding colorings on the actual interval. The AP predicate
    and the two colors here agree with Green14.mixedMonoAPGuaranteeSet. -/
theorem number_of_colorings :
    Nat.card {c : Set.Icc (1 : ℕ) 217 → Fin 2 // Avoids c} = 2 :=
  count_from_classification exactly_two

#print Coloring
#print Avoids
#print number_of_colorings
#print axioms number_of_colorings
end W217
