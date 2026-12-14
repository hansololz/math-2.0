# Research log

## 2026-12-13 Windows setup

PowerShell passed n = 0 through 999 and both residues modulo two. Separate solver tests passed for roots of x^2 - 1 modulo 8, no roots of x^2 + 1 modulo 3 and a coefficient beyond 64 bits. No formal verification yet.

WinGet, Python, Git, Elan, Lake and Ollama were unavailable on the shell PATH. Connections to PyPI, GitHub and local Ollama failed. Install stopped at WinGet. No model drafts or Lean results.

Next question - Does the existing Lean theorem compile with the pinned Mathlib and expected axioms after native installation?

## 2026-12-13 Installation retry

Offline demo and solver tests passed. Install stopped because WinGet is missing. Shell HTTPS connections to python.org, GitHub, PyPI and ollama.com failed. A simulated WinGet printed all four package commands including Python 3.15. No packages installed or Lean checks run.

Next question - Does the online WinGet catalog supply the current stable tools, and does Build succeed with Python 3.15?

## 2026-12-13 Docker workflow check

Git 2.56.1.windows.2 and Ollama 0.40.22 ran by absolute path. Ollama listed no models. Docker CLI unavailable on PATH and WSL status denied to sandbox. Can the Windows user run docker compose version and build both demo images?

## 2026-12-13 Docker retry

Docker CLI and Compose are now available. Compose configuration validated. Buildx instances directory and Docker Engine pipe access were denied. Neither demo check was verified. Can a session with Docker access build both images and run compute and lean?

## 2026-12-13 Native Windows run

PowerShell passed 1,000 cases, both parity classes and three solver tests. Python 3.15 indexed two documents in the local environment. Pip found no candidates for SymPy or z3-solver. Elan and Lake were missing from PATH and Ollama listed no models. No Lean verification or model drafts.

Next question - Can pip reach a package index with compatible distributions for the Python checks and JupyterLab?

## 2026-12-13 Local model tests

Installed Qwen3 8B and 14B via Ollama. Both returned 135 for residues 2, 3, 5 modulo 7, 11, 13, confirmed by enumeration over 0 through 1000. Both gave 16 for 2^100 mod 17. The strict output check rejected LaTeX, then both passed after accepting a terminal boxed 16. Both ran fully on GPU. These are arithmetic checks only.

Windows denied execution of the WinGet Elan initializer. PyPI socket access failed with 10013 and GitHub HTTPS failed. No Lean check. Can setup.cmd Build complete from a network-enabled Windows terminal?

## 2026-12-13 Research skill smoke test

Qwen3 8B suggested n = 0 and n = 1. Direct multiplication confirms products 0 and 2. The PowerShell demo passed both residues and 1,000 cases. This tests local delegation and finite evidence only. Can Lean verify the full theorem once the toolchain is available?

## 2026-12-13 Independent critic and checkpoint

Refuted intermediate claim. In a deliberate test, Qwen3 14B challenged the inference that opposite parity forces n+1 to be even. Direct check at n = 0 gives n+1 = 1. Reuse that inference only under the additional hypothesis that n is odd.

Informal proof. For consecutive integers n and n+1, split on the parity of n. If n is even it supplies a factor of two. If n is odd then n+1 is even and supplies that factor. In either case 2 divides their product, including at zero.

Next question - Once Lake and Mathlib are available, does `.\lab.cmd Verify demo` check Proof.lean with the expected axioms? No formal verification in this run.

## 2026-12-13 Readiness check

Local passed 1,000 demo cases and solver tests. Solve returned 1, 3, 5, 7 modulo 8 for x squared minus one. Both Qwen3 models passed Benchmark. The venv contains only pip. Lake and Elan are absent from PATH and .local/mathlib is missing. Can Build and Test complete in a network-enabled terminal?

## 2026-12-13 Independent installation stages

Build attempted both stages and exited 1. PyPI access failed with WinError 10013, GitHub HTTPS failed and Windows denied elan-init execution. Local passed. Can the separate Python and Lean demos pass in a regular network-enabled PowerShell session?

## 2026-12-13 Installed dependencies check

Python imports and pip check passed. PowerShell and Z3 both passed 1,000 cases and both parity classes. Ollama lists both models. Elan lists Lean v4.36.0 with ELAN_HOME set, and Mathlib.olean exists. Verify demo stopped with Windows error 5 opening Lake.olean under the sandbox account. Does setup.cmd Test pass under the installing account?

## 2026-12-13 Launcher and documentation checks

Check now finds Elan and Lake. Test passed the PowerShell solver, pip check, imports and Z3 demo, then exited 1 on Lake.olean access error 5. Benchmark separately returned True for both models. Solve returned 1, 3, 5, 7 for x squared minus one modulo 8. No formal verification. Does the installing user's PowerShell pass .\setup.cmd Test and print the expected axioms?

## 2026-12-13 Solver dependency audit

Reviewed tracked scripts and skills. lab.cmd List showed only demo. setup.cmd Check reported WinGet missing from PATH. setup.cmd Local passed offline tests and indexed two documents. lab.cmd Solve returned 1, 3, 5, 7 for x^2 - 1 modulo 8. Direct venv Python check.py and PowerShell each passed 1,000 cases and both parity classes. No Lean, model or Docker run. No mathematical failure or change to proof status. The repository builds the SQLite index but has no reader. Does anything outside the repository use it?

## 2026-12-13 Native cleanup and Lean verification

After removing Docker and indexing, lab.cmd List found demo. setup.cmd Check found no WinGet. Local passed the offline suite including both parity classes and 1,000 cases. Solve returned 1, 3, 5, 7 for x^2 - 1 modulo 8. The venv Z3 demo passed and installed optional imports worked. No model run or fresh installation.

lab.cmd Verify demo hit sandbox error 5 opening Lake.olean. The approved retry outside the sandbox exited 0 with Lean v4.36.0. Proof.lean matches the exact target for every natural n including zero. The axiom report for consecutive_even lists propext, Classical.choice and Quot.sound. Lean-verified for this demo. Can the same checks pass on a fresh installation without Extras?
