# Square packing research log

## 2026-12-14 · Folder setup

Prepared from the [selection notes](../starter-shortlist/log.md) and sources in [problem.md](problem.md). Created with .\lab.cmd New mse-2049089 -Source https://lefttosolve.com/p/mse-2049089. Setup only. No model delegation, timed campaign or submission.

Transcribed the 37-piece column of [Vol Case's Appendix A](https://volcase.com/articles/research-square-packing-38-squares) as integer coordinates in [volcase-37.csv](volcase-37.csv). The default .\lab.cmd Run mse-2049089 passed the partial control. A separate cell enumeration found 18,898 distinct occupied cells in bounds and 146 unused. Full-solution mode correctly rejected the partial CSV, an out-of-bounds placement of side 11 and a placement overlapping side 38.

.\lab.cmd Verify mse-2049089 exited 0 with Lean 4.36.0. Inspected the printed Target and compared the proposition text with the tracker snapshot ignoring whitespace. Statement Git blob 8abca5760733e48bd5aa704cdd8ef4b4edf6fc96. This is a goal definition only. No proof or axiom audit is claimed.

Next use [resume.md](resume.md) to test rearrangements allowing side 11. No search for a solution started.
