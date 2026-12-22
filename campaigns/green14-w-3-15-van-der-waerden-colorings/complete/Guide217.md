# The two colorings that stop at 217

**Verified locally on 22 December 2026 with Lean and Mathlib 4.36.0.** The project launcher accepted the two-coloring count and the second proof of the Green14 target. The declarations use only propext, Classical.choice and Quot.sound.

How can an interval of length 217 avoid both a red three-term progression and a blue fifteen-term progression? Color these positions red, starting at 1, and all other positions blue.

~~~text
 10  14  22  26  27  33  45  50
 60  61  71  79  84  88 101 102
111 119 130 140 145 147 153 155
156 168 174 184 185 197 198 207
~~~

The second coloring reverses this one, sending each red position `i` to `218 − i`. The two differ at 10. The first coloring comes from [Ahmed, Table 1](https://math.colgate.edu/~integers/j6/j6.pdf#page=7). The value W(3,15) = 218 is already recorded in [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433). No priority claim is made for the classification.

## Why neither coloring extends

The following table gives one obstruction for each new color. All the earlier terms have the indicated color.

| Coloring | Add red at 218 | Add blue at 218 |
|---|---|---|
| Ahmed | 130, 174, 218 | Start at 8 and add 15 fourteen times |
| Reversed | 50, 134, 218 | Start at 162 and add 4 fourteen times |

To rule out length 218 it therefore suffices to show that these two colorings exhaust the possibilities for length 217. This proof uses a separate search on 217 positions. The direct proof on 218 positions is unnecessary for this argument.

## What the classification proves

* [Witness217](Witness217.lean) checks the reversed example and shows that the two prefixes differ. Red means true in the search and color 0 on the one-based interval. Bit 0 represents position 1.
* [Exact217](Exact217.lean) characterizes the valid prefixes of functions from natural numbers to booleans. Only indices 0 through 216 are constrained. Functions differing only outside that range describe the same coloring.
* [Count217](Count217.lean) transfers validity in both directions using the same interval and set predicate as Green's question. It constructs a bijection with the booleans once the prefix classification holds. [Finite217](Finite217.lean) gives `W217.number_of_colorings`, the cardinality of the valid colorings on the actual interval. Its value is 2.
* [Extend217](Extend217.lean) checks both endpoint obstructions, and [ViaPrefix](ViaPrefix.lean) deduces `Green14.W_3_15 : W 3 15 = 218` with the lower bound and interval bridge in [Connect218](Connect218.lean).

## Why the search covers all cases

[Coverage217](Coverage217.lean) fixes the midpoint, then compares the four innermost reflected pairs. At the first disagreement, reverse if necessary so the red point lies on the left. Retain both equal-color branches until a disagreement or the fourth pair. An initial red triple gives an immediate contradiction. The surviving 24 cases are listed in the case ledger. The first digit of the label records the midpoint color, and following digits record equal pairs, with 1 for red. D means the next pair differs. E means all four tested pairs agree.

[Core217](Core217.lean) keeps a mask of all possible red positions. Two reds forbid the third position of a red triple, including the possibility that the third position is a midpoint. Every row of length 15 must have a red point, forcing a unique remaining possible red point and refuting a branch with none. When a point is undecided, both choices must be checked. These rules are justified by a compatibility invariant for an arbitrary avoiding coloring.

At a surviving endpoint, `identify` proves both directions of equality. The candidate mask bounds every possible red position. Actual marked points in reflected order certify the converse. The exact mask is in [Catalogue217](Catalogue217.lean). The search found 62,704,211 contradictions, 197,754,744 forced red moves and one surviving representative in class D00. [Classified217](Classified217.lean) combines all 24 classes. It lists the representative up to reversal.

The split data are untrusted. The Python restoration procedure works out forced moves and row witnesses again using four-bit progression counts. It chooses the greatest available difference and endpoint for each witness type, with contradictions taking precedence. The Lean files directly verify each hint and reject invalid checks. The result of the Python program is never assumed as a theorem.

## Reproduction

Use Python 3.11 or later and an existing Lean 4.36.0 installation with matching Mathlib. Review all files and make sure the system has enough free memory and disk for large terms and several GB of build products. A full check takes many hours. No install, upload or other network operation is needed. Use a fresh output folder and keep unrelated build products off LEAN_PATH.

If this is the compact archive, first run `python reconstruct217.py ../restored217` from the extracted directory to generate the Lean files in a new folder. The split hints use 62,704,188 bytes before compression. Once restored, use the directory containing all 1,051 Lean sources. The full archive already contains them.

From the math-2.0 workspace root in Windows PowerShell, with the complete source directory at .local/verify217, run

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:LEAN_NUM_THREADS = '1'
$env:PYTHONUTF8 = '1'
$proof = (Resolve-Path .local/verify217/verify217.py).Path
$v = (Resolve-Path .local/venv/Scripts/python.exe).Path
& $v $proof
if ($LASTEXITCODE) { throw 'Source audit failed' }
Push-Location .local/mathlib
try {
    lake env $v $proof --compile ../build217
    if ($LASTEXITCODE) { throw 'Lean check failed' }
} finally {
    Pop-Location
}
~~~

The first invocation checks the source list and hashes in sources.tsv and validates the import order. The second uses one Lean worker, saves its logs, and checks printed declarations and axiom reports. The allowed axioms are propext, Classical.choice and Quot.sound. The compact reconstruction and file hashes alone cannot establish a proof. See LICENSE, NOTICE and the comments in the sources for attribution.
