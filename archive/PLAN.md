> Historical record. See the [README](../README.md) for current commands.

# Math 2.0 research plan

For current setup and verification, follow the [readiness guide](../README.md#check-an-existing-installation). The milestones and dated entries below preserve earlier decisions and environment states.

Recorded 2026-12-13 from [Plan open problem solving](codex://threads/01a270bd-7eab-7b63-af42-93f5407690c0), [Explain Docker’s purpose](codex://threads/01a27191-f9c5-7222-814b-12a03acb9c92) and the workspace files. Several earlier replies were truncated in the available history. This record covers the recoverable plans and flags open decisions.

## Goal

Work on open mathematics problems with reproducible experiments and independently checkable proofs. Use the RTX 5080 for routine local work to save time and paid tokens. Preserve useful partial results, failed approaches and precise open questions so another session can continue the research.

## How to divide the work

| Task | Tool | Evidence to keep |
| --- | --- | --- |
| Short drafts and suggestions for edge cases | Ollama on Windows with Qwen3 8B or 14B | Useful suggestions and how they were checked |
| Problem selection, mathematical reasoning, proof design and critique | ChatGPT or Codex | Exact hypotheses, proposed lemmas and first unsupported inference |
| Exact calculations, witness searches and symbolic work | SageMath, Python, SymPy and Z3, with JupyterLab for exploration | Reproducible scripts, bounds, seeds and independently checked witnesses |
| Formal verification | Lean 4 with Mathlib | Statement, toolchain, compiler output and axiom report |
| Continuity | Git, Markdown and SQLite full-text search | Dated notes in Markdown. Rebuild the search index with `lab.ps1 Index` |

The local model defaults to 8B. Compare both models before assigning more work to either. The existing benchmark checks only whether each returns 16 for 2^100 modulo 17 and records timing and token counts. It cannot establish proof quality.

## Architecture and decision history

The initial discussion considered Ubuntu under WSL2. The later setup plan uses WSL2 as Docker Desktop's backend with no separate Ubuntu installation. This is the configuration implemented in [setup.ps1](../setup.ps1), [lab.ps1](../lab.ps1) and compose.yaml.

- Keep Ollama native on Windows. `Ask` and `Benchmark` use its local API. `New` and `List` use PowerShell alone.
- Keep computation and proof checking separate so their dependencies can be reproduced and updated independently. The compute image uses SageMath 10.10, Z3 5.5.0.0 and JupyterLab 4.6.7. It can write problem files. The Lean image uses Mathlib v4.36.0 and its specified Lean toolchain. It reads problem files through a read-only mount.
- Review publisher notices and dependency changes before upgrades. Rebuild and repeat the demos after changes. The version pins do not freeze all indirect dependencies.

**Open alternative discussed on 2026-12-13.** Running the tools directly in Ubuntu on WSL2 could reduce background services. No migration was agreed or performed. It would require managing dependencies, replacing the Docker calls in setup and in `Run`, `Verify`, `Index` and `Notebook`, and checking the same demos and file access behavior. The resource savings have not been measured.

## Implementation milestones

The scripts and sample files exist. Installation and test results remain unconfirmed. Follow the [setup instructions](../README.md) for the commands. The earlier conversation also discussed installing components individually.

1. **Check the host.** Use `setup.ps1 Check` to inventory WinGet, Git, WSL, Docker, Ollama and NVIDIA tooling. Check what is already installed before repeating installation.
2. **Prepare Windows.** For the current configuration, install or update WSL2 without a separate distribution, restart if requested, then install Git, Docker Desktop and Ollama. Start Docker in Linux container mode and start Ollama. Reopen PowerShell.
3. **Build the lab.** The Build stage initializes Git if needed, validates Compose, builds both images and runs both demos. Keep the results of each step.
4. **Prepare local inference.** The Models stage pulls both Qwen3 sizes. Budget roughly 15 GB for models plus separate space for images and Mathlib. Check GPU use with `ollama ps` after inference.
5. **Verify the setup.** The Test stage repeats both demos and writes `.local/benchmark.csv`. Expect the [computation](../campaigns/demo/check.py) to check 0 through 999 and both parity classes. Inspect the [Lean proof](../campaigns/demo/Proof.lean) of divisibility of n(n+1) by 2 for every natural number, including its axioms. This is a known theorem.
6. **Start the first research problem.** Choose a candidate using the cycle below. Confirm that the notes are searchable and that another session can reproduce the first result.

## Research cycle

Follow [AGENTS.md](../AGENTS.md) and the research workflow. Start each session with `lab.ps1 List` and read the selected problem's `problem.md` and `log.md`.

1. Compare the original source, recent papers and [Left to Solve](https://lefttosolve.com/join) attempts. Rank candidates by tractability and the value of partial results. Record competing formulations, dates, links, definitions and quantifiers. Use `lab.ps1 New <id> -Source <exact-https-url>`.
2. Write `check.py` with a known example and explicit search limits. Run `lab.ps1 Run <id>`. Check every witness against all hypotheses. State the precise scope of a negative search.
3. Split the argument into lemmas, test boundary cases and record gaps. Seek independent review without revealing the proposed conclusion first when feasible.
4. Write `Proof.lean` with Mathlib and `#print axioms`. Run `lab.ps1 Verify <id>`. Inspect warnings and dependencies. Reject placeholders, new axioms and weakened goals. Compare the formal statement with the original.
5. Distinguish finite evidence, proof candidates, checked theorems and novelty. Recheck the literature and target repository toolchain before preparing any submission. Keep a dated log of evidence, failures and the next question.

Treat downloads as data and review code before running it. No automatic paid requests or submissions. The current setup has no scheduled jobs or unattended agents.

## Earlier discussion and unresolved plans

Rechecked on 2026-12-13. The history still cuts off several replies. The middle column records what the earlier conversation or workspace establishes. The last column lists open questions for future planning.

| Topic | Recovered detail | Still open |
| --- | --- | --- |
| Model selection and delegation | The original question was whether local inference could save time and tokens compared with using ChatGPT alone. The scripts support Qwen3 8B and 14B on the RTX 5080, reported in the earlier thread as having 16 GB of VRAM. | Which tasks justify the larger model, and when should Codex take over? |
| Alternative models and tools | The conversation considered an all-ChatGPT workflow and a hybrid workflow. The workspace implements the hybrid approach. | Which other models or tools were evaluated, and why were they kept or dropped? |
| Other mathematics projects | The earlier comparison highlighted Left to Solve's shared research, contributor workflow and Lean verification standards. The next entry began with Aristotle, then the text cut off. | What lessons came from Aristotle or any other projects in the missing comparison? |
| Optional software and enhancements | The earlier installation guide separated essentials from optional tools. The lab supports interactive notebooks and local search. | The full optional software list and proposed enhancements are unavailable. |
| Architecture rationale | The prior recommendation split the math tools into two containers and kept GPU inference native. A later suggestion considered direct installation in WSL2. | How much setup effort, disk space and maintenance would each approach require on this machine? |
| Long-term roadmap | The documented workflow covers problem selection through verification and preparation for submission. | No further milestones, deadlines or target problems could be confirmed. |

### Proposed follow-up beyond the first problem

These are new suggestions to address the gaps. They remain open for discussion.

1. Compare both local models on the same small set of drafting and edge-case tasks. Record elapsed time, token counts, corrections and missed cases. Use the results to refine the division of work.
2. Reproduce the first experiment and proof from the saved notes in a fresh session. Record missing dependencies and any steps that required undocumented context.
3. Review the first problem's partial results and remaining gaps. Decide whether to continue, seek independent review or move to another candidate. Update the candidate list and record the reason.

## Dated project log

**2026-12-13** — The earlier thread reached Docker installation questions. It did not establish that installation succeeded. The workspace inventory returned only `demo`, which has no problem statement or research log files. PowerShell blocked direct script execution and Git was unavailable on that shell's PATH. A process-scoped PowerShell invocation successfully listed the lab. No builds, model downloads or proof checks were performed during this review.

**Next question** — Which prerequisites are already working on this machine, and can the existing setup run the two demos? Record the check results before deciding whether to change the backend.

## 2026-12-13 Native Windows update

Docker deferred. README.md describes the new default. Offline tests passed. WinGet unavailable in the execution shell, full installation pending. See campaigns/demo/log.md for evidence and the next check.
