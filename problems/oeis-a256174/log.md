# Boomerang Fractions research log

## 2026-12-14 · Folder setup

Prepared from the [selection notes](../starter-shortlist/log.md) and the sources in [problem.md](problem.md). Created with .\lab.cmd New oeis-a256174 -Source https://lefttosolve.com/p/oeis-a256174. Setup only. No model delegation, timed campaign or submission.

.\lab.cmd Run oeis-a256174 passed. SymPy checked the fold and numerator-difference identities for one through four runs. Fraction arithmetic replayed the 2(B+1)-move construction for B from 1 to 20. Neither check establishes minimality.

.\lab.cmd Verify oeis-a256174 exited 0 with Lean 4.36.0. Inspected the printed Target and ShortReturn and compared their text with the tracker snapshots ignoring whitespace. Parent statement Git blob cecf2a95724b4f8bb261adc9b1c283b2bb542b69. These are goal definitions only. No proof or axiom audit is claimed.

Next use [resume.md](resume.md) to investigate the four-run equation. No search for a solution started.
