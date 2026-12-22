# A local Lean proof that W(3,15) = 218

**Lean 4.36.0 accepted the full theorem on 22 December 2026.** The [root file](GreenFourteen.lean) states `Green14.W_3_15 : W 3 15 = 218` with no hypotheses. The [printed declaration and axiom report](GreenFourteen.report.txt) list only `propext`, `Classical.choice` and `Quot.sound`. The project launcher also checked the same source. A separate audit compared all 952 pieces and 19 case statements with the states assigned to them.

This is a formalization of a known numerical result. See [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433) and [Ahmed's 217-position example](https://math.colgate.edu/~integers/j6/j6.pdf#page=7). The [Left to Solve target](https://lefttosolve.com/p/Green14.W_3_15) uses a different Lean release. Local verification does not award points. [PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287) contains earlier work on particular steps.

## Smallest download

[Download the source generator](../../../.local/lts21/bundles/Green14-rebuild.zip) or start with the [rebuild instructions](../REBUILD.md). The archive is 180,722 bytes, SHA-256 `eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709`. It contains the search code and the proof rules, with no saved search trees. On this Windows machine, rebuilding from the extracted archive reproduced all 976 direct proof files in 47 minutes and all 1,051 classification files in 38 minutes. Each file matched the one compiled by Lean. Those timings cover source generation and comparison. A full Lean build takes additional time.

## Compact follow-up for Left to Solve

The [local follow-up review](Followup.md) covers 59 Lean proofs and 15 reductions in one archive for cases 42 through 45. All 74 passed on Lean 4.36.0. Their four prerequisites are part of the previously submitted first batch.

## Exactly two colorings at 217

[The classification proof](Guide217.md) gives a second derivation of W(3,15) = 218. A separate search on 217 cells found one avoiding coloring up to reversal. Lean checked all 1,015 pieces, all 24 case joins and the resulting [characterization](Exact217.report.txt). In the [original finite interval formulation](Finite217.report.txt), exactly two colorings avoid both forbidden progressions. Each fails for both possible colors at 218. [The final equality](ViaPrefix.report.txt) uses this classification and shares the lower bound and interval bridge with the direct proof. Both routes passed the project launcher on 22 December 2026.

The compact archive recomputes the source data from 62,704,188 split indices. All 1,051 Lean files were recovered and compared byte for byte. [The classification source list](sources217.tsv) and [the 24 cases](cases217.tsv) are available here. Build the two proofs into separate directories since each defines `Green14.W_3_15`.

| Length 217 archive | Bytes | SHA-256 |
|---|---:|---|
| [Compact reconstruction](../../../.local/lts21/bundles/Green14-splits-217.zip) | 51,800,595 | `51d2a49eabcfbad29f0e4ee5baac9fb6b650dac455580d851370f25ecde3444c` |
| [All 1,051 sources](../../../.local/lts21/bundles/Green14-classification-217.zip) | 672,141,645 | `c0ad134b5ebc5837fa2cfc99d02e5bbe583725ee67173ac571cc4f54a7dfbf02` |

## Reading the direct proof

Let red mean color 0 and blue mean color 1. The theorem says that 218 is the least interval length such that all two-colorings contain a red three-term or a blue fifteen-term arithmetic progression.

**Why 217 is possible.** On the interval from 1 through 217, color these 32 positions red and the remaining 185 blue.

~~~text
 10  14  22  26  27  33  45  50
 60  61  71  79  84  88 101 102
111 119 130 140 145 147 153 155
156 168 174 184 185 197 198 207
~~~

[Connect218.lean](Connect218.lean) proves that the witness avoids all forbidden progressions. It also proves monotonicity, so the witness excludes every smaller length. [lower.py](lower.py) independently tests the 11,664 triples and 1,575 progressions of length 15, then cross-checks by midpoints and runs in residue classes. For this coloring, adding red at 218 completes the triple 130, 174, 218. Adding blue completes the progression from 8 to 218 with difference 15. The full upper bound must handle every coloring.

**Why 218 is impossible.** Renumber positions from 0 through 217. Consider a hypothetical coloring avoiding both types of progression. Every progression of length 15 must then contain a red point. The proof searches for such a coloring, maintaining a set that includes every possible red position.

1. When a point is red, each previously selected red point rules out the third point of any red triple they would complete. These exclusions include both choices of an outside point and the midpoint when it is integral.
2. If a progression of length 15 has only one possible red point, it must be red. If it has none, the branch is impossible.
3. To split on a point, both its red and blue branches must be refuted. The checking procedure accepts a witnessed contradiction or two verified branches. Running out of fuel fails.

[Kernel218.lean](Kernel218.lean) proves these rules for arbitrary hints. It represents sets by natural numbers and checks a progression's start, positive difference and end before using a row witness. A test of the red set handles the singleton rule. The untrusted search program decides which hints to supply. Each computational leaf is checked by reduction in the Lean kernel. [Controls218.lean](Controls218.lean) contains positive and negative tests.

[Cover218.lean](Cover218.lean) compares the four innermost pairs of reflected positions. At the first disagreement, reverse the interval if needed to put the red member on the left. The equal-pair cases are retained and cases that already exhibit a red triple are discharged. This gives 19 hypotheses. The [case ledger](cases.tsv) accounts for every one, with a total of 64,111,252 terminal contradictions and 191,012,858 forced red moves in the original search.

[GreenFourteen.lean](GreenFourteen.lean) combines the cases, the coverage theorem and the lower bound. [Connect218.lean](Connect218.lean) contains the exact two set definitions from the [pinned AP library](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean) and the two definitions of the guarantee set and `W` from [Green's problem 14](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/14.lean#L214). Both translations between the zero-based search and the one-based set definition are proved. The cardinality condition in the set definition excludes a zero common difference for the two lengths here. The solution does not import the question's unproved declaration.

## Checking the two top-level steps

[The endpoint argument](Endpoints.md) applies the direct proof to both hypotheses of the first published reduction. The [printed results](ViaReduction.report.txt) show the unconditional red and blue cases followed by the equality from the reduction. The [optional add-on](../../../.local/lts21/bundles/Green14-endpoints.zip) contains the three files, reports and instructions. Its SHA-256 is `c4e5347f8d638ea0a6818a69e04c5c4826ae8ed91aedbc40427eb3216d8d91d0`.

## Reproduction

The large files are local workspace artifacts, outside Git. The two ZIPs below contain no compiled proof modules. Use either one. Check its SHA-256 before unpacking, review the programs and use an existing Lean 4.36.0 environment with matching Mathlib. No installation, paid request or network access is part of verification.

| Archive | Bytes | SHA-256 |
|---|---:|---|
| [All 976 Lean sources](../../../.local/lts21/bundles/Green14-independent-218.zip) | 665,189,017 | `54a6290d18da34e664f873b5c4be1ee96e1d28e34776b5df612c1b581d7e62d8` |
| [Compact split data](../../../.local/lts21/bundles/Green14-splits-218.zip) | 52,939,352 | `efd0f21a9bc15966f7dcde8f242c6da304bd80e0454ff71b5a8d0efc01546d9d` |

The compact version uses [reconstruct.py](reconstruct.py) to recover all row witnesses from the split choices. The independent reconstruction run on 22 December 2026 recovered all 64,111,252 terminal conflicts and reproduced all 976 Lean source files byte for byte. The [source manifest](sources.tsv) includes the expected size and digest of each file. Hash checks measure file integrity. Verification requires a Lean build.

For a quick local check using the previously compiled files, run these commands from this workspace root in PowerShell. The campaign's older `Proof.lean` is preserved as a separate step. The full root is `complete/GreenFourteen.lean`.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:LEAN_NUM_THREADS = '1'
$env:PYTHONUTF8 = '1'
$job = 'campaigns/green14-w-3-15-van-der-waerden-colorings/complete'
.\lab.cmd Memory -PlannedGiB 12
.\lab.cmd GPU
.\.local\venv\Scripts\python.exe "$job/lower.py"
$root = (Resolve-Path "$job/GreenFourteen.lean").Path
$old = $env:LEAN_PATH
$env:LEAN_PATH = (Resolve-Path '.local/lts21/full24').Path
Push-Location .local/mathlib
try {
    & "$HOME/.elan/bin/lake.exe" env lean -j1 -DautoImplicit=false $root
    if ($LASTEXITCODE) { throw 'Lean failed' }
} finally {
    Pop-Location
    $env:LEAN_PATH = $old
}
~~~

For a clean verification, follow the archive README in a fresh directory. The compact version first uses RESTORE.md. [verify_sources.py](verify_sources.py) checks the manifest, then its `--compile` option checks all modules with one Lean process at a time. Allow several GB for sources and build products, and many hours for the full check. The smaller case-checking runs in this workspace are recorded in [the log](../log.md).

Additional checks exported the complete dependencies of the generic search rules, case coverage, interval translation and lower bound as Lean terms. Lean’s bundled checker replayed each of those exports in a fresh kernel. These are supplementary checks on those parts of the proof. The axiom reports for the full proof come from the original Lean build.

The independent direct proof reuses mathematical arguments and checker ideas credited in the Lean sources. See [LICENSE](../upstream/LICENSE) and [NOTICE](../upstream/NOTICE). The new branching data were computed locally.

