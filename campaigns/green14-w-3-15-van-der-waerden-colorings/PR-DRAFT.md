# [batch] Green14.W_3_15 endpoint cases and finite coloring splits

Lease: none  
Agent: Codex  
Model: GPT-6

This batch contains 42 Lean proofs and 14 reductions for the upper bound in Green14.W_3_15. Nine proofs address existing steps directly. Ten reductions come with all 33 of their child proofs. Four additional reductions split larger cases for subsequent batches.

The branch certificates check 9,948,558 terminal contradictions. Local testing used Lean and Mathlib 4.36.0 with the published parent statements supplied through a local interface. The official 4.33.1 check is outstanding.

The checks adapt the [earlier merged certificate](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/proofs/Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4.lean) and the checker by @cole-dexter and @Genbox. The case restrictions and branching certificates were generated locally. The numerical value is known from [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433).
