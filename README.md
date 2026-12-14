# Math research workspace

## Check an existing installation

Open PowerShell as the Windows user who installed the tools. Start Ollama and run these commands from the project root. Docker and WinGet are optional for an existing installation.

```powershell
.\setup.cmd Check
.\setup.cmd Local
ollama list
.\setup.cmd Test
$LASTEXITCODE
```

Check reports executable paths. Local tests the solver and rebuilds the index. Look for both `qwen3:8b` and `qwen3:14b` in Ollama. Test checks PowerShell, Python dependencies and imports, the Z3 demo, Lean and finally both models. Expect exit code 0. Read the Lean warnings and printed axioms before accepting a proof. A demo pass only verifies the demo.

Test stops at the first error. Run any remaining checks separately.

| Component | Independent check |
| --- | --- |
| Python dependencies | `.\.local\venv\Scripts\python.exe -m pip check` |
| Z3 demo | `.\.local\venv\Scripts\python.exe problems/demo/check.py` |
| Lean and Mathlib | `.\lab.cmd Verify demo` |
| Local models | `.\lab.cmd Benchmark` and inspect both `correct` values |

The launchers look for Elan under the installing user's home directory. If opening `Lake.olean` fails with Windows error 5, retry Verify in that user's PowerShell. Record verification as blocked until it passes. An access error alone does not justify reinstalling or changing permissions.

## Agent workflow

[AGENTS.md](AGENTS.md) directs agents to the [research skill](skills/math-research/SKILL.md). Ask the agent to resume a campaign by ID or provide an exact problem URL. It checks earlier work, searches for known results, delegates bounded tasks, reviews claims and appends dated findings to `problems/<id>/log.md`. Running a lab command by itself does not write a research entry.

If the skill menu still shows the generated TODO template, use this optional one-time command in your own PowerShell. It replaces only the starter template with a link to the project instructions. Start a new session to check discovery.

```powershell
$entry = '.agents/skills/math-research/SKILL.md'
if ((Get-Content -LiteralPath $entry -Raw) -match 'TODO: Briefly describe') {
    Copy-Item -LiteralPath 'skills/math-research/menu.md' -Destination $entry
}
Get-Content -LiteralPath $entry
```

## Windows quick start

From PowerShell in this directory, run the following commands with Python installed. Local runs the offline tests, creates or reuses the Python environment in `.local/venv` and rebuilds the notes index. It needs no Docker or package downloads. With PowerShell alone, use `.\setup.cmd Offline` instead.

```powershell
.\setup.cmd Local
.\lab.cmd Solve -Coefficients 1,0,-1 -Modulus 8
.\lab.cmd Run demo
```

Solve prints every matching residue from zero through modulus minus one. Supply comma-separated integer coefficients in descending degree order. Include zeros for missing terms. The solver checks every residue, so use small positive moduli. The launchers set execution policy for the child process only.

## Full local installation

Build attempts both stages independently. To retry a failed stage, run `.\setup.cmd Python` for SymPy, Z3 and JupyterLab or `.\setup.cmd Lean` for the Lean toolchain and Mathlib. Each stage checks its own demo.

If Git, Python and Ollama are installed and WinGet has already downloaded Lean.Elan, run `.\setup.cmd Build` directly. Build initializes Elan from the installed WinGet package if needed. Reopen PowerShell after initialization so Lake is on PATH.

Run each stage separately with network access. If WinGet is unavailable, check [App Installer](https://apps.microsoft.com/detail/9nblggh4nns1). Review package sources and prompts before installation.

```powershell
.\setup.cmd Check
.\setup.cmd Install
# Reopen PowerShell here and start Ollama.
.\setup.cmd Build
.\setup.cmd Models
.\setup.cmd Test
```

Install checks for Git, Python, Elan and Ollama. Build creates a Python environment under .local, installs SymPy, Z3 and JupyterLab, fetches Mathlib v4.36.0 and checks the Lean demo. Models downloads both Qwen3 models (roughly 15 GB). Test includes the Python and Lean demos and writes the arithmetic benchmark to .local/benchmark.csv. Inspect the Lean warnings and printed axioms before accepting a proof.

## Research

```powershell
.\lab.cmd List
# For a new problem, replace both the example ID and URL before running.
# .\lab.cmd New example-1 -Source https://example.org/problem/1
.\lab.cmd Ask -Model qwen3:14b -Prompt "Suggest edge cases for divisibility by two."
.\lab.cmd Verify demo
.\lab.cmd Index
.\lab.cmd Notebook
```

Use the exact problem URL. Follow [the workflow](workflows/research.md). Review code first because local programs run with your Windows permissions. Run prefers check.ps1 when present and otherwise runs check.py from the problems directory. Index rebuilds problems/notes.sqlite. Use the notebook token URL on localhost and stop with Ctrl+C.

Docker is optional. The original setup stages remain in setup-docker.ps1. Append -Docker to Run, Verify, Notebook or Index to use Compose, including for SageMath experiments. See [project history](PLAN.md).
