# Green14. Two proofs of W(3,15) = 218

For any red-blue coloring of 1 through 218 there is a red arithmetic progression of length 3 or a blue one of length 15. At length 217 exactly two colorings avoid both. They are reversals of each other.

**This package can regenerate the Lean sources for either proof without saved search data.** It includes the deterministic C searches, Python code that writes the proof terms, the Lean checking rules and the complete expected source manifests. It contains no executables or compiled Lean modules. The two proofs share interval definitions and some checking rules.

## What to read

1. [The direct proof](complete/GreenFourteen.lean) eliminates all possibilities on 218 positions. [The report](complete/GreenFourteen.report.txt) shows the precise theorem and axioms. The proof of the [bit-mask rules](complete/Kernel218.lean) uses only Lean's Init. The [19 initial cases](complete/Cover218.lean) are exhaustive by reflection and have 64,111,252 terminal contradictions in the search.
2. [The second proof](complete/ViaPrefix.lean) classifies valid 217-position prefixes. See [the two representatives and the argument](complete/Guide217.md), the [exact cardinality](complete/Finite217.report.txt) and the [final equality](complete/ViaPrefix.report.txt). There are 24 initial cases and 62,704,211 terminal contradictions, plus one surviving coloring up to reflection.
3. [The interval translation and lower bound](complete/Connect218.lean) use the definitions from [the pinned formalization](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/14.lean#L214). Neither route imports an unproved declaration of the answer. [The optional endpoint argument](complete/Endpoints.md) uses the direct proof to prove the two top-level steps in the first published reduction.
4. [lower.py](complete/lower.py) is a small, separate Python check of both known colorings, including the extension obstructions. It takes no arguments. This checks the examples only.

The numerical value is known. See [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433), [Ahmed's example](https://math.colgate.edu/~integers/j6/j6.pdf#page=7), and the [Left to Solve question](https://lefttosolve.com/p/Green14.W_3_15). This is local work on Lean and Mathlib 4.36.0. No claim of publication, priority, site acceptance or credit is made.

## Rebuild from source

Read the scripts and C sources before running them. Use an existing Python 3.11+ installation, a local compiler and matching Lean and Mathlib 4.36.0. No network access or installation is needed. On 64-bit Windows use a Clang and LLD tool directory and a CPU with POPCNT. A build writes native search code into a new compiler folder under the chosen destination. Only the source generation uses this code. Lean verification never imports a native search library. Each run uses one search or Lean worker. Allow several GB of free disk space, sufficient RAM for Mathlib, and many hours.

From the math-2.0 workspace root in Windows PowerShell, assuming the archive was extracted to .local/green14-kit, choose one board number. Use 218 for the direct proof. Use 217 for the classification proof. Keep their build directories separate, since both define the theorem with the same name.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:LEAN_NUM_THREADS = '1'
$env:PYTHONUTF8 = '1'
$n = 218
$kit = (Resolve-Path .local/green14-kit).Path
$py = (Resolve-Path .local/venv/Scripts/python.exe).Path
$tools = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin"
$dest = Join-Path (Resolve-Path .local).Path "rebuild$n"
.\lab.cmd Memory -PlannedGiB 15
.\lab.cmd GPU
& $py "$kit/complete/lower.py"
if ($LASTEXITCODE) { throw 'Witness check failed' }
& $py "$kit/complete/regenerate.py" $n $dest --tool-dir $tools
if ($LASTEXITCODE) { throw 'Regeneration failed' }
$check = if ($n -eq 218) { 'verify_sources.py' } else { 'verify217.py' }
Push-Location .local/mathlib
try {
    & "$HOME/.elan/bin/lake.exe" env $py "$dest/sources/$check" --compile "$dest/build"
    if ($LASTEXITCODE) { throw 'Lean check failed' }
} finally {
    Pop-Location
}
~~~

For an initial test, use `--only T1001` with board 218 or `--only E01001` with 217 on the generation command. Use a different destination for a full run. A single case cannot build the theorem. The generator also has a separate compilation path for little-endian Unix systems with Clang or GCC. Only the Windows configuration was tested here.

## What is checked

The searches recompute all branch decisions. The two case tables record only starting colors, totals, depth and digests, plus the surviving mask for the prefix case. They cannot supply any of the millions of forced moves or refutations. Each output is compared with the matching file in [the direct manifest](complete/sources.tsv) or [the classification manifest](complete/sources217.tsv). This tests reproducibility. The subsequent Lean compilation checks the actual reasoning, including all pruning steps. Axiom reports allow only `propext`, `Classical.choice` and `Quot.sound`.

Detailed source credits in the Lean files are part of this package. See [LICENSE](upstream/LICENSE) and [NOTICE](upstream/NOTICE).
