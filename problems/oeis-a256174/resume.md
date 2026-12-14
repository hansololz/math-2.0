# Start Boomerang Fractions

Prepared 2026-12-14. No timed research session has started. Read the [statement](problem.md), [log](log.md) and [formal goals](Proof.lean). Recheck tracker status and pending proofs first.

## Reproduce the starting checks

From the project root in PowerShell, run the following in a dedicated shell. The affinity mask selects two of the current machine's 16 logical processors.

    (Get-Process -Id $PID).ProcessorAffinity=3
    $env:LEAN_NUM_THREADS='2'
    .\lab.cmd Run oeis-a256174
    .\lab.cmd Verify oeis-a256174

[check.py](check.py) uses SymPy to check the polynomial identities and exact fractions to replay the construction. Verify prints the local propositions. A successful run by itself proves no theorem.

## First task · exclude four runs

Use N = B(B+1) and the list order in ShortReturn. A run r sends a positive numerator-denominator pair (u,v) to (r u + N v, N u). Start at (1,1) and read from the right. A return is equivalent to the final numerator minus denominator being zero. This difference need not use a reduced fraction.

| Length | Balanced list | Reason it cannot return |
|---|---|---|
| 1 | None | A positive run cannot balance zero. |
| 2 | [s,s] | Difference s² is positive. |
| 3 | [a,a+c,c] | Difference (a+c)(N(a−c)+ac) cannot vanish because 0 < ac < N. |

Four runs have the form [s−y,x,y,s−x] with 0 < x,y < s < B. The exact difference is

    (s² − 2xy) N² + xy(x−y) N + xy(s−x)(s−y).

If it vanishes, N divides xy(s−x)(s−y). Test this together with the requirement that the quadratic discriminant be a square. Treat s² = 2xy separately before dividing by the leading coefficient. For each surviving tuple, replay the original rational fold and check both prime-power assumptions. A bounded negative search is only finite evidence.

If this stalls, factor the two consecutive coprime integers B and B+1 separately and track how each prime power can divide the four factors. Save failed bounds and reproducible controls in the log. The longer-list goal remains open even after a proof of ShortReturn.
