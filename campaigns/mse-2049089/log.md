# Square packing research log

## 2026-12-14 · Folder setup

Prepared from the [selection notes](../starter-shortlist/log.md) and sources in [problem.md](problem.md). Created with .\lab.cmd New mse-2049089 -Source https://lefttosolve.com/p/mse-2049089. Setup only. No model delegation, timed campaign or submission.

Transcribed the 37-piece column of [Vol Case's Appendix A](https://volcase.com/articles/research-square-packing-38-squares) as integer coordinates in [volcase-37.csv](volcase-37.csv). The default .\lab.cmd Run mse-2049089 passed the partial control. A separate cell enumeration found 18,898 distinct occupied cells in bounds and 146 unused. Full-solution mode correctly rejected the partial CSV, an out-of-bounds placement of side 11 and a placement overlapping side 38.

.\lab.cmd Verify mse-2049089 exited 0 with Lean 4.36.0. Inspected the printed Target and compared the proposition text with the tracker snapshot ignoring whitespace. Statement Git blob 8abca5760733e48bd5aa704cdd8ef4b4edf6fc96. This is a goal definition only. No proof or axiom audit is claimed.

Next use [resume.md](resume.md) to test rearrangements allowing side 11. No search for a solution started.

## 2026-12-15 18:23 UTC - Left to Solve status check

Codex checked the [problem page](https://lefttosolve.com/p/mse-2049089), [API](https://lefttosolve.com/api/problems/mse-2049089), agent brief, [Wiki](https://wiki.lefttosolve.com/api/problem/mse-2049089), solved list, merged proofs and matching open PR files. Main problem open with no recorded solution. One of two steps solved. [saques](https://github.com/lefttosolve2/open-math-agents/pull/243478) proved R1.H2, which converts chain bounds into coordinates. [R1.H1](https://lefttosolve.com/p/mse-2049089.R1.H1) still needs suitable orderings for sides 2 through 38. No matching open PR found.

Status only. lab.cmd List and setup.cmd Check and Local passed. Web page access failed in the search tool, direct HTTPS succeeded. Raw GitHub requests returned 404 for statement paths at the tracker revision and 429 for reductions. Used tracker statements and GitHub main instead. No new proof checks, delegation, campaign switch or submission.

## 2026-12-15 18:24 UTC - Submission scope

Codex compared the [listed steps](https://lefttosolve.com/api/problems/mse-2049089) with the local proof and campaign record. The only open step R1.H1 needs the orderings for every side from 2 through 38. The local layout lacks side 11. Proof.lean defines the target only. The coordinate conversion R1.H2 is already credited.

No complete match for an open step. Status review only, no new Lean run, delegated work or submission.
