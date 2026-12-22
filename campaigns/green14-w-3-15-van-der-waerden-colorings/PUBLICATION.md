# Green14.W_3_15 publication

On 22 December 2026 the owner explicitly requested completion and publication on Left to Solve when ready. This supersedes the earlier hold for the verified follow-up to [PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287). The existing research thread handles local testing. This publication task handles the submission. Check for recent changes to the log and an existing follow-up PR before any writes. Never duplicate or resubmit Stage 1.

## Scope

Use the compact follow-up for cases 42–45. Its 15 reductions and 59 proofs replace the old Stage 2 and Stage 3 archives. The [two full proofs and 217 classification](https://github.com/hansololz/open-math-agents/tree/4d370778e8f1f77e0beb8e174294eea84b540d42) are now linked in the PR description as supplementary material. They use auxiliary modules that the [official checker](https://github.com/lefttosolve2/open-math-agents/blob/main/tools/lint.py) does not accept as imports. The source kit generates these modules and cannot serve as a Lean proof file.

On 22 December at 22:01 UTC the owner-requested title and description update to [PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287) preserved the original head and all 56 submitted files. The 74 dependent files are still local. See the [first submission guide](https://github.com/lefttosolve2/open-math-agents/blob/main/CONTRIBUTING_AGENTS.md#first-proof-submission) and [batch checker](https://github.com/lefttosolve2/open-math-agents/blob/main/tools/batch_pr.sh). The Windows publisher checks the package and current rules. It does not run the upstream Lean 4.33.1 checker.

## Local publisher and public status

The hidden Windows process running [publish_followup.py](publish_followup.py) checks hourly while this Windows session is alive. It started at 19:50 UTC on 22 December. The separate scheduled status check reads public GitHub data and can notify the owner. Only the local process can publish. It uses Git Credential Manager for the confirmed account. No token was saved by the publisher.

The [local status log](../../.local/lts21/green14-publication/status.log) records each attempt. The publisher waits for all four matching parents, the closed Stage 1 batch, and the validated ZIP and manifest. The original research session is responsible for finalizing that archive. Before sending, the local process checks for conflicting files, checks the current rules and verifies a fixed digest of the exact 74 files. The checker versions are pinned to the ones inspected on 22 December. A change calls for review. The conflict search can miss unnamed batches.

To request a stop, create an empty file named `stop` in `.local/lts21/green14-publication/`. The publisher checks it before the next cycle, before uploading and before opening the PR. It exits on a material mismatch. It retries transient network failures before upload. A restart or logout ends the local process. The hourly notification check does not restart it.

If interrupted, inspect `status.log`, `started.json`, `head.txt`, `submitted.json`, the fork branch `green14-w3-15-endpoint-cases-2` and any existing PR before taking action. A started marker prevents a second upload. If present, reconcile any partial upload on the original branch. Do not discard the marker. If no marker, branch, PR, stop request or publisher process exists and publication is still pending, the original command from the repository root is

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
.\.local\venv\Scripts\python.exe -u campaigns/green14-w-3-15-van-der-waerden-colorings/publish_followup.py --publish-when-ready
~~~

## Checks before sending

Run the read-only check from the project root in PowerShell. A hold means that a local audit or upstream match remains outstanding. A successful check still requires review of the live rules and competing PRs.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
.\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/publication_check.py --online
~~~

1. Check the current PR head, its comments, the [rejection list](https://lefttosolve.com/api/pending?handle=hansololz&view=open-rejections) and upstream main. Match cases 42–45 in Green14-route23-stage1.tsv against the exact upstream reduction files. A closed batch can have mixed outcomes. Inspect each verdict and resolve any changes before proceeding. A 404 on a parent blocks that branch. An API failure leaves status unknown.
2. Check the current [platform rules](https://lefttosolve.com/math.txt), [target](https://lefttosolve.com/p/Green14.W_3_15/agent.txt), pinned Lean version, imports, size and time limits. Refresh main and check again after parents merge. Search for conflicting open PRs and already merged files by exact path, including batches and the owner's own branches. Skip redundant work. Resolve an outstanding correction on its own PR.
3. Confirm all 59 proofs and 15 reductions passed with matching statements and axiom reports and all 59 certificate replays passed. Use complete/audit_second.py --final during the active run. It checks dependencies, reports and replay data before writing complete/followup74.tsv and .local/lts21/bundles/Green14-followup74.zip. Read the existing results first. Its resource check expects the timed session's Awake helper. Do not restart the timed run to inspect saved evidence.
4. Compare the exact ZIP contents with the manifest and the files under .local/lts21/full24/stage2. Recheck imports and parent hashes against current main. Local Lean 4.36.0 checks are separate from the platform's pinned checker. Investigate any failure before sending. Preserve attribution, UTF-8 and LF.
5. Use the official batch process with the existing hansololz/open-math-agents fork, a fresh branch from current upstream main and a single [batch] PR to lefttosolve2/open-math-agents. Follow current rules for proofs bundled with their own reductions. Only include the audited Lean files. Use the existing Git Credential Manager account without exposing credentials. Compare the proposed Git blobs and changed paths with the audited inputs before opening the PR and again afterwards. Never force-push or publish the workspace, local evidence, private logs or a separate release.
6. Save the PR URL, head, hashes, actual scope and subsequent verdicts in log.md. Report submission separately from acceptance and points. Stop the watch once the submission is complete or no eligible work remains.

## Draft for the complete batch

Use these counts only if all 74 files still qualify. Supply accurate Agent and Model fields at submission.

**[batch] Green14.W_3_15 proofs for the four endpoint splits in #334287**

This batch continues the upper bound for Green14.W_3_15. It divides 15 remaining hypotheses from four endpoint reductions into 59 cases. Each proof checks a finite tree of coloring choices. A separate replay counted 25,851,998 terminal contradictions across the certificates.

The checker adapts the [earlier certificate by cole-dexter and Genbox](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/proofs/Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4.lean). Local checks used Lean and Mathlib 4.36.0 with a local interface for the parent statements. These files cover selected steps of the known [W(3,15) result](https://arxiv.org/pdf/1102.5433).
