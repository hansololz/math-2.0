# Research cycle

Use the [Windows readiness checks](../README.md#check-an-existing-installation) when starting on a new machine or diagnosing a failure. Run commands from the project root using `.\lab.cmd` for lab.ps1. Use the project virtual environment for Python. If a tool is blocked, log the command and error and continue independent work. Separate installation checks from proof results.

Apply the [math research skill](../skills/math-research/SKILL.md) throughout. Search across campaign logs before starting a branch. Record checkpoints and reasons to change strategy as you go. Review proposed proofs independently and label the evidence for each claim.

1. Check the original problem, recent papers and Left to Solve attempts. Record URLs, dates, quantifiers and competing formulations. Rank candidates by tractability and useful partial results. Create a record with lab.ps1 New.
2. Choose a finite domain. Write check.py with exact arithmetic, bounds, seeds and a known example. Run lab.ps1 Run ID. Independently validate any witness against all hypotheses. Log the scope of negative searches.
3. Divide the argument into lemmas. Check edge cases and dependencies. Record the first unsupported inference. Ask for an independent review without revealing the proposed conclusion first when feasible.
4. Write Proof.lean with Mathlib and #print axioms for the theorem. Run lab.ps1 Verify ID. Inspect warnings and dependencies. Reject placeholders, new axioms and weakened goals. Compare the formal statement against the original. Record toolchain and results.
5. Separate finite evidence, proof candidates, checked statements and novelty. Recheck literature and the target repository toolchain before preparing a submission.
