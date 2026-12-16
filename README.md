# Math research workspace

## Check an existing installation

Open PowerShell as the Windows user who installed the tools. Start Ollama and run these commands from the project root. WinGet is only needed for the Install stage.

```powershell
.\setup.cmd Check
.\setup.cmd Local
ollama list
.\setup.cmd Test
$LASTEXITCODE
```

Check reports executable paths. Local tests the solver and prepares the Python environment. Look for `gpt-oss:20b` in Ollama. Test checks PowerShell, Python dependencies and the Z3 import, the Z3 demo, Lean and finally GPT-OSS 20B. Expect exit code 0. Read the Lean warnings and printed axioms before accepting a proof. A demo pass only verifies the demo.

Test stops at the first error. Run any remaining checks separately.

| Component | Independent check |
| --- | --- |
| Python dependencies | `.\.local\venv\Scripts\python.exe -m pip check` |
| Z3 demo | `.\.local\venv\Scripts\python.exe campaigns/demo/check.py` |
| Lean and Mathlib | `.\lab.cmd Verify demo` |
| Local model | `.\lab.cmd Benchmark` and inspect the `correct` value |

The launchers look for Elan under the installing user's home directory. If opening `Lake.olean` fails with Windows error 5, retry Verify in that user's PowerShell. Record verification as blocked until it passes. An access error alone does not justify reinstalling or changing permissions.

## Agent workflow

[AGENTS.md](AGENTS.md) directs agents to the [research skill](.agents/skills/math-research/SKILL.md). Ask the agent to resume a campaign by ID or provide an exact problem URL. It checks earlier work, searches for known results, delegates bounded tasks, reviews claims and appends dated findings to `campaigns/<folder>/log.md`. Running a lab command by itself does not write a research entry.

## Windows quick start

From PowerShell in this directory, run the following commands with Python installed. Local runs the offline tests, creates or reuses the Python environment in `.local/venv`. It needs no package downloads. With PowerShell alone, use `.\setup.cmd Offline` instead.

```powershell
.\setup.cmd Local
.\lab.cmd Solve -Coefficients 1,0,-1 -Modulus 8
.\lab.cmd Run demo
```

Solve prints every matching residue from zero through modulus minus one. Supply comma-separated integer coefficients in descending degree order. Include zeros for missing terms. The solver checks every residue, so use small positive moduli. The launchers set execution policy for the child process only.

## Full local installation

Build attempts both stages independently. To retry a failed stage, run `.\setup.cmd Python` for Z3 or `.\setup.cmd Lean` for the Lean toolchain and Mathlib. Each stage checks its own demo.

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

Install checks for Git, Python, Elan and Ollama. Build creates a Python environment under .local, installs Z3, fetches Mathlib v4.36.0 and checks the Lean demo. Models downloads only `gpt-oss:20b` (roughly 14 GB). Test includes the Python and Lean demos and writes the arithmetic benchmark to .local/benchmark.csv. Inspect the Lean warnings and printed axioms before accepting a proof.

## Research

Each directory in [campaigns/](campaigns/) keeps one research record. [CURRENT.md](campaigns/CURRENT.md) identifies the default campaign for a request to continue. Specifying an ID takes precedence. Creating a campaign leaves the selection unchanged.

Campaign folders use `<source>-<id>-<short-title>`, such as [oeis-a211384-divisibility-sequences](campaigns/oeis-a211384-divisibility-sequences/). Use the full folder name in paths. The launcher accepts the short ID or the full name for `Run`, `Verify`, `Awake`, `AwakeStatus` and `StopAwake`. An exact folder name takes precedence. If more than one folder matches a short ID, choose the full name from `.\lab.cmd List`.

`.\lab.cmd New` creates six files. Use `-Title` to append a short description to the ID. The launcher lowercases the title and converts separators to hyphens. You can also supply the complete folder name directly. Keep the combined name within 64 characters.

| File | Purpose |
| --- | --- |
| `problem.md` | Original source, definitions and exact question |
| `resume.md` | Latest checkpoint and restart instructions |
| `queue.md` | Next steps in priority order |
| `log.md` | Dated attempts, evidence and failures |
| `check.py` | Reproducible experiments |
| `Proof.lean` | Formal statement and proofs |

The two code files start with notices until you add an experiment or theorem. A successful run of a starter file only checks the launcher and environment.

```powershell
.\lab.cmd List
.\lab.cmd Run oeis-a211384
.\lab.cmd Run oeis-a211384-divisibility-sequences
# For a new campaign, replace the example ID, title and source.
# .\lab.cmd New example-1 -Title "Square packing" -Source https://example.org/problem/1
.\lab.cmd Ask -Effort low -Prompt "Suggest edge cases for divisibility by two."
.\lab.cmd Verify demo
```

Ask uses only `gpt-oss:20b`. Choose `-Effort low`, `medium` (default) or `high`. Use the exact problem URL. Review code first because local programs run with your Windows permissions. Run prefers check.ps1 when present and otherwise runs check.py from the campaigns directory.

### Memory during research

Run `.\lab.cmd Memory` to see available RAM, remaining Windows commit
capacity and whether the launcher would allow a worker or model request.
Commit headroom is the system commit limit minus current committed bytes.
It can run low even with free RAM.

| Operation | Minimum available RAM | Minimum commit headroom |
| --- | ---: | ---: |
| `Run` except the offline demo, and `Verify` | 6 GiB | 8 GiB |
| `Ask` and `Benchmark` | 22 GiB | 24 GiB |

The launcher checks before starting. It allows one lab model request per
Windows session at a time and asks Ollama to unload the model after the
response. The additional 16 GiB is an estimate for the local 20B model
and its runtime. Other programs and direct API calls can still consume
memory. These checks do not reserve capacity or change the paging file.

The [A211384 block workers](campaigns/oeis-a211384-divisibility-sequences/reproduce.md)
also check while running. On a memory stop, let other jobs finish, check
headroom again and resume from the last complete block. For a new heavy
worker, check both counters between batches and allow for upcoming allocations.

Run the memory tests without loading a model or exhausting real memory.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File tests/memory.ps1
.\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/test_memory.py
```

### Sleep during timed research

The math-research workflow asks Windows to prevent automatic idle sleep until the session deadline. The display can turn off and you can still put the computer to sleep manually. The hidden PowerShell helper releases its request when stopped or when the deadline arrives. It leaves your power plan unchanged.

To manage a request manually, use the problem ID and an absolute UTC deadline. For example, these commands request two hours and check the helper. They do not start research.

```powershell
$deadline = [DateTime]::UtcNow.AddHours(2).ToString('yyyy-MM-ddTHH:mm:ssZ')
.\lab.cmd Awake oeis-a256174 -UntilUtc $deadline
.\lab.cmd AwakeStatus oeis-a256174
```

To release the request early, run `.\lab.cmd StopAwake oeis-a256174`. If the agent disconnects, the helper can remain active until the deadline.

## Optional symbolic math and notebooks

Run `.\setup.cmd Extras` to install and check SymPy and JupyterLab. Start JupyterLab with `.\lab.cmd Notebook` and use the localhost token URL. Stop it with Ctrl+C.

See the [archived project plan](archive/PLAN.md) for earlier design decisions.
