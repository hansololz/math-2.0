# Green14 follow-up for cases 42 through 45

**All 74 files passed the local audit on 22 December 2026.** This is one candidate follow-up to [PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287). It combines the work of the previously prepared second and third batches. It uses the 15 hypotheses of four reductions in that first PR. It needs those parent reductions to be accepted upstream.

[Review ZIP](../../../.local/lts21/full24/review74/Green14-followup74.zip) · [File-by-file results](review74.tsv) · [Audit program](audit_second.py) · [Independent replay](replay_second.py)

The ZIP contains exactly 15 reductions and 59 Lean proofs. It has 7,810,120 bytes and SHA-256 `fe835d5c5bd27bd64b0c5e5767e63ea1bc3d191e945f1a6a3579747c8b303c48`. The original files total 18,715,612 bytes. The largest file has 512,759 bytes. Preserve LF line endings.

## What the proofs check

Each reduction partitions the possible colors of selected positions among three or four cases. Its main theorem shows that the cases cover the parent. The 59 proofs between them discharge 144 distinct branch paths. A branch contains a compressed sequence of points to test. Some choices can be computed directly from the current set of possible red positions. The checker follows both resulting color choices. Every completed branch must contain a checked contradiction.

[check_second.py](check_second.py) uses Lean and Mathlib 4.36.0. It compiles the exact parent propositions in local interfaces, their four first-stage reductions, the 15 follow-up reductions, and all the new proof sources with inspection commands appended. The checked declarations are the reduction's `main` and each file's `OMA.solution`. The reductions use only `propext`. The proofs use `propext`, `Classical.choice` and `Quot.sound`. Two uses of older conditional names per proof produced deprecation warnings on 4.36.0.

As a separate test the Python program reads the proof words from the 59 Lean sources themselves. It recovers 25,851,998 terminal contradictions and 77,574,029 forced moves. Its 129,277,881 total nodes include 2,951 extra terminal nodes from forced points written out as binary branches above the compressed blocks.

## Limits of the check

The longest individual proof took 1,401.042 seconds in this run. The highest observed working set for one proof was 3,957,395,456 bytes. Platform timing and memory accounting may differ. This review does not replace the Lean 4.33.1 check on Left to Solve, a current parent and competing-file check, or an actual site verdict. Points remain subject to closure of the full proof tree under the [platform rules](https://lefttosolve.com/math.txt).

The review ZIP is a local copy kept outside the automated publisher's input directory. The full independent formalizations of the root and of the two valid colorings at 217 are [separate artifacts](README.md).
