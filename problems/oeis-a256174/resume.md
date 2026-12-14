# Start Boomerang Fractions

Session started 2026-12-14 08:52:09 UTC for 8 hours. Deadline 2026-12-14 16:52:09 UTC. Read the [statement](problem.md), latest [log](log.md) and [formal goals](Proof.lean). First target oeis-a256174.R1.H2.R1.H1.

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

## 09:04 UTC checkpoint

The latest log supersedes the initial task outline. Elapsed 12 min, remaining 7 h 48 min. The formal four-run obstruction and three-run nonreturn compiled with the standard axiom audit. For the rational search set $env:BF_FOUR='1200' before .\lab.cmd Run oeis-a256174. No independent global solution yet. Next review, unify the short-list lemmas, then strengthen the necessary conditions. Public GET snapshots are cached as data under .local/bf-dec14. Do not run downloaded code.

## 09:20 UTC checkpoint

Elapsed 28 min, 7 h 32 min remaining. The four-run square condition is verified in Proof.lean. [Projection.lean](Projection.lean) now checks independently and proves the fixed-cofactor, fixed-length bound for all prime powers. Integrate later with .\lab.cmd Verify oeis-a256174. Scratch check in the capped shell from root:

    $env:Path="$HOME\.elan\bin;$env:Path"
    $f=(Resolve-Path problems/oeis-a256174/Projection.lean).Path
    Push-Location .local/mathlib
    try { lake env lean $f } finally { Pop-Location }

Next prove the bound on the prime base independently of the length and test consequences. See log.md for the mathematical scope. No worker running at this checkpoint.

## 09:27 UTC checkpoint

The projection code is integrated in Proof.lean, the canonical file. .\lab.cmd Verify oeis-a256174 checks both the prime_power_family result for arbitrary exponents with sufficiently large prime base and prime_power_alone against the exact minimum. Elapsed 35 min, remaining 7 h 25 min. See log.md for provenance and audit. The earlier scratch Projection.lean is redundant. Next target exceptional primes and the general balanced obstruction. No worker running.

## 09:35 UTC checkpoint

43 min elapsed, 7 h 17 min remaining. Canonical Proof.lean passes. See pair_bound, endpoint_bounds, twice_prime_power. Future edits to Projection.lean unnecessary. No running local worker. Current special gap B=2·5^e or B+1=2·5^e, with two adjacent internal runs q=5^e and each side having only light runs. Next use p-adic matching of tails and real pair constraints. Broader goals four-run exclusion for all B, and general longer words.

## 09:52 UTC checkpoint

1 hour elapsed, ~7 hours left until 16:52:09 UTC. Integrated Proof.lean is the single Lean source, with the theorem twice_power covering ALL prime bases and positive exponents. The earlier Five.lean and Projection.lean scratch modules have been integrated. .\lab.cmd Verify oeis-a256174 (capped as above) and $env:BF_FIVE='1' followed by .\lab.cmd Run oeis-a256174. Both passed. No worker running. Next write a clean account of the proof and explore generalizing p-adic matching. No complete proof of the unrestricted conjecture.

## 10:02 UTC checkpoint

1 h 10 min elapsed, ~6 h 50 min remaining. [twice-power.md](twice-power.md) gives the m=2 argument. First cofactor-three pilot saved in three.jsonl. Set $env:BF_THREE='all' then .\lab.cmd Run oeis-a256174 to fill any missing first-pass rows. Script skips already recorded cases including limits. See latest log for the seven full parameters with interrupted searches, and p=2,5 still to tackle. No active worker after pilot. Next optimize exact small exponent case and reevaluate limits.


## 10:10 UTC checkpoint

1 h 18 min elapsed, ~6 h 42 min remaining until 16:52:09 UTC. [three-power.md](three-power.md) and verify_three.py cover m=3, p≥7 by exact computation. Use $env:BF_CERT='all' then .\lab.cmd Run oeis-a256174 with affinity 3 to reproduce (162 checks, 3036967 nodes). This supersedes discovery limits in the prior checkpoint. No active worker. Next test multiple disjoint p-adic centers and small bases. Neither unrestricted target nor full four-run case solved.


## 10:24 UTC checkpoint

Elapsed ~1 h 32 min, remaining 6 h 28 min. Small-base pilot stalled at deep partial words. Four-run search BF_BAND=20000 BF_M=4 passed, no target root. Log records new two-large-prime proof candidate, next Lean scratch Large.lean importing Proof, already refreshed .local/bf-dec14/Proof.olean. Maintain the original deadline, 16:52:09 UTC.


## 10:34 UTC checkpoint

Elapsed ~1 h 42 min with ~6 h 18 min remaining. Verified canonical Proof.lean including large_neighbor, two_large_primes, base_by_length and prior results. No Lean scratch pending. Reproduce using the capped Verify and $env:BF_COVER='1000000' then .\lab.cmd Run oeis-a256174. No active worker. Next study all-length finite spectral exclusions and possible improvements. Cached public data .local/bf-dec14/board.txt has brennanmceachran's exact sieve notes 2400118..2517132 and tro-readme.txt the earlier spectral approach. No external submissions or calls for review.


## 10:54 UTC checkpoint

Elapsed 2 h 2 min, ~5 h 58 min remaining to 16:52:09 UTC. See log.md for lattice.py, spectrum.py, moments.py, check_moments.py and charges.py experiments. The public list is cached in .local/bf-dec14/pub120.jsonl. In a capped shell set BF_CONTROL=1 BF_COMPARE=1 BF_SPECTRUM=120 then .\lab.cmd Run oeis-a256174 to rerun the independent 120 pilot. BF_FROM=121 BF_SPECTRUM=200 used for next range. No worker running. First open multiplier at 153. Directional charge pilot leaves 16. Next investigate the p-adic compression lemma and try B=153. No results beyond 120 accepted yet, no general resolution.


## 11:12 UTC checkpoint

Elapsed 2 h 20 min, ~5 h 40 min remaining to 16:52:09 UTC. No active jobs. See log.md for the integral-word grammar and peak search. Set BF_CLIMB='189,150,19;189,148,19' and use .\lab.cmd Run oeis-a256174 to reproduce the two peak pilots. Eleven preliminary exclusions by this method, twenty by charge tests. Five survivors through 200. Next build tokenization for maximal squares p² and test directly. For a p-unit r, split [[r/p²,T],[T,0]] into L1=(r,pT,0,r) and L2=(r²,0,prT,−T²) in light notation, applied in that order. The c component of L2 needs the factor p. Their product is r² times the desired matrix.

## 11:21 UTC checkpoint

~2 h 29 min elapsed, 5 h 31 min left to 16:52:09 UTC. Preliminary pilot through 200 now excludes every multiplier. This still needs independent checking before acceptance. Use BF_DIRECT=1 BF_SQUARE='195,7' with .\lab.cmd Run oeis-a256174 for the controls. B=175 special call (add lab integration later) via .\.local\venv\Scripts\python.exe after sys.path.insert(0,'problems/oeis-a256174'): import squares as a, contiguous as c. fee=c.high_costs(). tab,_=a.atomplan(175,120,5,3,24,112,lambda w:a.variance_energy(w)<=95748 and fee(w),wall=85,cap=250000). Then a.walk(tab,175,120,5,-1,3,24,112,lambda w:a.energy(w)<=95748 and fee(w),48,wall=60,trace=True,tie=True). Expected None after 5832 visits. See log for coarse alternative, next independent checker and writeup. Keep B=104 separate.

## 11:38 UTC checkpoint

Elapsed 2 h 46 min, ~5 h 14 min left to 16:52:09 UTC. No active worker. Independent verifier completed B=2..200 with exact exclusions and exit 0. See finite.md for proof and lab command, and audit200.txt under .local/bf-dec14 for the transcript. B=1 is immediate. The full conjecture remains open. The local reviews of compression stopped at their token cap, so the remaining review was by hand. Next seek a general proof, in particular for four runs. Read earlier approaches and revisit only with new bounds or structure.

## 11:47 UTC checkpoint

Elapsed ~2 h 55 min, ~5 h 05 min left to 16:52:09 UTC. New Lean-verified multiplier_class in canonical Proof.lean. No running workers. The cached scratch Proof.olean predates that theorem. For endpoint notation use a=s−y, b=s−x, h=s−a−b, U=xy, V=ab. See 10:23 log for the old endpoint test with opposite names. Investigate gcd(N²,N−a), gcd(N²,N+b) by factoring B and B+1. Neither square class obstruction solves the unrestricted four-run step.

## 12:01 UTC checkpoint

Elapsed 3 h 09 min, 4 h 51 min left until 16:52:09 UTC. New canonical Lean theorems pronic_denominator and four_power_bound verified. The scratch Proof.olean predates both. No jobs running. BF_ENDPOINTS='100000' completed in two ranges with no 4-run survivor. See log 12:00 UTC for next proposed m≤100 finite reduction. No universal solution yet.

## 12:06 UTC checkpoint

Elapsed ~3 h 14 min, remaining 4 h 46 min to the original 16:52:09 UTC deadline. No jobs running. See power-check.md and the independent BF_VERIFY_POWER=100 computation through .\lab.cmd Run oeis-a256174. It establishes a bounded-cofactor result for four runs. Latest canonical Proof.lean hash 266E77E8699766127A1B0B00C2B16EC387001CFF05BEC5429764B2E3C51CD2CF. Neither ShortReturn nor Target proved. Next broaden the unbounded argument, avoiding a bare repeat of the earlier p=2,5 cofactor-three tail search which failed even at precision 80–100.

## Closed 2026-12-14 17:32 UTC

Deadline expired during an interruption following the 12:16 UTC scratch check. No campaign workers running. Time remaining zero. Continue only in a new session. Read the last log entry. In addition to the canonical checks above, [Quarter.lean](Quarter.lean) has a separate Lean proof of prefix_quarter. Rebuild the cached module before checking it against current Proof.lean. In the capped PowerShell shell at project root use

    $root = (Resolve-Path problems/oeis-a256174).Path
    $env:LEAN_PATH = (Resolve-Path .local/bf-dec14).Path
    $env:Path = "$HOME\.elan\bin;$env:Path"
    Push-Location .local/mathlib
    try {
      lake env lean -R $root -o "$env:LEAN_PATH/Proof.olean" "$root/Proof.lean"
      if ($LASTEXITCODE -eq 0) { lake env lean "$root/Quarter.lean" }
    } finally { Pop-Location }

Then integrate and audit. Next prove a splice lemma for a nonempty positive balanced return with least run count and subtotal < B. If the scaled displacement at an interior prefix of at least two runs has denominator ≤4, prefix_quarter forces equality to the integer imbalance. With positive imbalance replace that prefix by a single run of this length. With nonpositive imbalance extend the last prefix run by the negated imbalance and discard the suffix. Check the parity subtotals and strict length reduction. The unrestricted four-run problem and larger lengths both remain open.
