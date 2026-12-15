# Resume A175799

Selected for the next research session on 2026-12-15. No timer, job, lease or submission is active for this folder. Earlier campaigns remain paused. Read [problem.md](problem.md), [log.md](log.md) and [Proof.lean](Proof.lean) first.

From the project root in PowerShell, reproduce the starter checks.

```powershell
.\lab.cmd List
.\lab.cmd Run oeis-a175799
.\lab.cmd Verify oeis-a175799
```

The Python script tests the screening logic on a short fixture. The Lean file only defines the target. Neither establishes the conjecture.

## First research pass

Suggested allocation for four hours. Use the requested duration and the math-research workflow when work starts. These are estimates for investigation, with no promised solution time.

1. **30 minutes** · Refresh [the tracker](https://lefttosolve.com/p/oeis-a175799), [agent notes](https://lefttosolve.com/p/oeis-a175799/agent.txt), [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a175799), OEIS and GitHub. Check new results, the coefficient convention and the exact scope of existing certificates.
2. **75 minutes** · Extend [check.py](check.py) to read certified digits, checking the floor using rigorous upper and lower bounds. For each k starting at zero, add (-1)^k d_k to the value and subtract k(-1)^k d_k from the derivative. Flag only n >= 1 with both totals zero. Use the reported 68 simple roots at −1 through n = 1,000,000 as a comparison, checking the counting convention for zero digits. Aim for 2,000,000 places if feasible. Recheck any hit with independent digit bounds and Horner evaluation.
3. **90 minutes** · If no hit, investigate a proof. Start by checking the reported rational-root reduction against the pinned definition. Identify the extra information about π needed to exclude −1. Keep irrational repeated roots as a separate obligation. If the finite search hits, prioritize validating the counterexample instead.
4. **45 minutes** · Review evidence, compile any new Lean results, print their statements and axioms, and update this file and the log. Record the precise search range and any unfinished work.

A finite miss at −1 leaves all other roots and larger prefixes open. Local research does not authorize claiming a lease, posting notes or submitting a pull request. See [the site protocol](https://lefttosolve.com/join.txt) if separately requested.
