import PublicSteps
import Cover218
import CL
import CL10
import CT1010
import CL100
import CT1001
import CT1000
import CL0
import CL01
import CT0110
import CL010
import CT0101
import CT0100
import CL00
import CL001
import CT0011
import CT0010
import CL000
import CT0001
import CT0000

namespace Local218

theorem both_steps :
    OMA.R_Green14_W_3_15_R1.H1 ∧ OMA.R_Green14_W_3_15_R1.H2 :=
  steps (W218.coverage
    W218.CL W218.CL10 W218.CT1010 W218.CL100 W218.CT1001 W218.CT1000 W218.CL0 W218.CL01 W218.CT0110 W218.CL010 W218.CT0101 W218.CT0100 W218.CL00 W218.CL001 W218.CT0011 W218.CT0010 W218.CL000 W218.CT0001 W218.CT0000)

theorem red_endpoint : OMA.R_Green14_W_3_15_R1.H1 := both_steps.1
theorem blue_endpoint : OMA.R_Green14_W_3_15_R1.H2 := both_steps.2

theorem via_merged_reduction : Green14.W 3 15 = 218 :=
  OMA.R_Green14_W_3_15_R1.main red_endpoint blue_endpoint

#print both_steps
#print axioms both_steps
#print red_endpoint
#print axioms red_endpoint
#print blue_endpoint
#print axioms blue_endpoint
#print via_merged_reduction
#print axioms via_merged_reduction
end Local218
