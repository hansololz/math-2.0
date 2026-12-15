# Start Boomerang Fractions

## Handoff for 2026-12-15

The eight-hour session ran from 08:46:40 to 16:46:40 UTC. The lower bound for arbitrary returns is **open**. No counterexample was found. Read [the current results](problem.md#current-results--2026-12-15-utc) and the last entries of [the run log](log.md) before restarting.

* The final [Lean file](Proof.lean) includes the signed shared-factor estimate and the necessary fixed-gap equations and congruence. Run `.\lab.cmd Verify oeis-a256174` in the local v4.36.0 environment. SHA256 is `F09CF211D6C5CBD496FD563E3D56F3599EB6B2C91B74ECE7FCFB4DA0546AA13E`.
* The [shifted estimate](shift-gap.md) and [40-gap exclusion](fixed-strip.md) are informal. The combined exclusion through \(B=60,000,041\) concerns at most four runs. The other verified ranges are in [wide.md](wide.md) and [power-large.md](power-large.md).
* For the full problem through 300, [220](case220.md) still needs lengths 40–50 at subtotal 196. Recheck the precision and table bounds before increasing MAXK. At [285](case285.md), 137 multiplier rows remain. Reproduce the disjoint partition with `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160` and the lab Run command below. The smallest remaining loss is 12 at 11 with \(s=245\).

For the latest session, see [current results](problem.md#current-results--2026-12-15-utc) and the checkpoints at the end of this file.

## Earlier session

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

Elapsed 28 min, 7 h 32 min remaining. The four-run square condition is verified in Proof.lean. [Projection.lean, later merged into Proof.lean](Proof.lean) now checks independently and proves the fixed-cofactor, fixed-length bound for all prime powers. Integrate later with .\lab.cmd Verify oeis-a256174. Scratch check in the capped shell from root:

    $env:Path="$HOME\.elan\bin;$env:Path"
    $f=(Resolve-Path campaigns/oeis-a256174-boomerang-fractions/Projection.lean).Path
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

~2 h 29 min elapsed, 5 h 31 min left to 16:52:09 UTC. Preliminary pilot through 200 now excludes every multiplier. This still needs independent checking before acceptance. Use BF_DIRECT=1 BF_SQUARE='195,7' with .\lab.cmd Run oeis-a256174 for the controls. B=175 special call (add lab integration later) via .\.local\venv\Scripts\python.exe after sys.path.insert(0,'campaigns/oeis-a256174-boomerang-fractions'): import squares as a, contiguous as c. fee=c.high_costs(). tab,_=a.atomplan(175,120,5,3,24,112,lambda w:a.variance_energy(w)<=95748 and fee(w),wall=85,cap=250000). Then a.walk(tab,175,120,5,-1,3,24,112,lambda w:a.energy(w)<=95748 and fee(w),48,wall=60,trace=True,tie=True). Expected None after 5832 visits. See log for coarse alternative, next independent checker and writeup. Keep B=104 separate.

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

    $root = (Resolve-Path campaigns/oeis-a256174-boomerang-fractions).Path
    $env:LEAN_PATH = (Resolve-Path .local/bf-dec14).Path
    $env:Path = "$HOME\.elan\bin;$env:Path"
    Push-Location .local/mathlib
    try {
      lake env lean -R $root -o "$env:LEAN_PATH/Proof.olean" "$root/Proof.lean"
      if ($LASTEXITCODE -eq 0) { lake env lean "$root/Quarter.lean" }
    } finally { Pop-Location }

Then integrate and audit. Next prove a splice lemma for a nonempty positive balanced return with least run count and subtotal < B. If the scaled displacement at an interior prefix of at least two runs has denominator ≤4, prefix_quarter forces equality to the integer imbalance. With positive imbalance replace that prefix by a single run of this length. With nonpositive imbalance extend the last prefix run by the negated imbalance and discard the suffix. Check the parity subtotals and strict length reduction. The unrestricted four-run problem and larger lengths both remain open.

## 2026-12-14 17:54:35 UTC · New eight-hour session

Requested duration 8 hours (28800 seconds), deadline 2026-12-15 01:54:35 UTC. New session for oeis-a256174 only. Awake confirmed PID 22412. Start with the current canonical Proof.lean and Quarter.lean, then prove a splice for shortest balanced returns and pursue the remaining obstructions. Prior session and deadlines are historical.

### 18:05 UTC checkpoint

About 10½ min elapsed, 7 h 49 min remaining to 2026-12-15T01:54:35Z. New session. Sharp.lean and Splice.lean scratch compiled and Sharp.lean content was appended to Proof.lean. See 18:05 log. Inspect .local/bf-dec14b/merged1.txt for the canonical audit or use the capped .\lab.cmd Verify oeis-a256174. Once it passes retire scratch copies. The new sharp bound is 4N ≤ s²d for the denominator d of N(V−1) at cuts after runs 2 through k−1 in a minimal return. Next look at growth of these denominators and the small-cofactor obstruction. Both main targets remain open.

### 18:10 UTC checkpoint

About 15 min elapsed, 7 h 45 min remaining. Merged prefix results passed full verification and [rounding.md](rounding.md) describes them. Active experiment gpu_band.py via .\lab.cmd Run oeis-a256174, parameters in log. Use a new BF_FROM at the next incomplete s if interrupted, BF_SAVE refuses to overwrite a previous file. Check AwakeStatus. No result about unbounded s yet.

### 18:23 UTC checkpoint

Elapsed about 28½ min, 7 h 31½ min remaining to 2026-12-15 01:54:35 UTC. [band.md](band.md) complete, including two GPU checks for the four-run range through subtotal 5 million. PowerBand.cs matched the old cofactor pilot and passed the new cutoff through m=350, then m=351..1300 so far in an active run to 1500, shell PID 23224 under affinity mask 3. See 18:20 log. Next independent check is a GPU kernel enumerating the two low positions and testing the discriminant of the quadratic in the missing run, for each allowed g. Prior lemma derivation [power-check.md](power-check.md). No unrestricted solution. No external submissions.

### 18:35 UTC checkpoint

Elapsed 41 min, ~7 h 19 min to 2026-12-15T01:54:35Z. No active research jobs. Full cofactor-1500 four-run result in [power-large.md](power-large.md), GPU and CPU agreed. Now pursuing all lengths for 201..300 and wider mathematical arguments. Use the latest log and boxes.py, cached box-201-300.jsonl (rows [B,primes,stats,[[s,exponents,[[D3,delta,D4],...]],...]] for nontrivial B). Do not rerun the costly BF_SPECTRUM pilot, use BF_BOX=300 BF_FROM=201 instead. See finite.md and audit_words.py on the existing height method. Check CPU masks as above and AwakeStatus, no changes to the deadline. Do not treat computational screens as proofs by themselves.

### 18:40 UTC checkpoint

About 46 min elapsed, ~7 h 14 min left. Deadline 2026-12-15 01:54:35 UTC. Awake active. No heavy jobs. Latest log covers bounded [pilot through 209](batch-201-209.jsonl). Use B=209, p=19, N=43890, T=2310 to develop uniform p-integral prefix bounds, compare to audit_words.py. Active task remains Boomerang Fractions only.

### 18:48 UTC checkpoint

54 min elapsed, ~7 h 06 min left to 2026-12-15T01:54:35Z. Awake active. See log.md and heights.py for B=209 mass pilot. Plan a streaming C# implementation using the same in-memory compiler and affinity mask as power_band.py. All cases above 200 are exploratory. Analytical lower bound still open. No running heavy jobs.

### 18:56 UTC checkpoint

1 h 02 min elapsed, 6 h 58 min remaining to 2026-12-15T01:54:35Z. Active pilot for B=209, p=19. See latest log and Peak.cs. Through excess 311 no surviving rows after charges, plus s=202 separately. Remaining 22 before s=194 result. The larger numbers are pilot evidence only. Maintain mask 3 and check AwakeStatus.

### 19:06 UTC checkpoint

About 1 h 11 min elapsed, 6 h 49 min to 2026-12-15T01:54:35Z. Awake active. One C# worker for B=209 (PID 19716, output .local/bf-dec14b/peak209c.txt via session 87189, BF_HS=188 BF_RC=312 BF_PEAK=209 BF_SEC=1200). See latest log for arc.md, center.md and tests waiting on the result. Other subtotals at 209 excluded in pilot only. Recheck the transcript if resuming, no automatic rerun.

### 19:16 UTC checkpoint

Elapsed ~1 h 22 min, remaining ~6 h 38 min to 2026-12-15T01:54:35Z. Peak.cs pilot closed 209. See latest log. Running CPU comparison BF_CHECK_BOX=229 BF_FROM=201 BF_SEC=1200 (session 16805, PID 25656, transcript .local/bf-dec14b/cpu229.txt) with affinity 3. Next an independent verification of p=19 case by midpoint pivot and direct closures, with up to two separators using the price bound. No other active jobs.

### 19:25 UTC checkpoint

1 h 31 min elapsed, 6 h 29 min left. Awake active. BF_CHECK_BOX=229 matched all cached candidates. BF_MID=209 midpoint checker matched all nonempty integral totals and cleared all C≤311 (last batch 28756991 nonempty words, heights 5,5 in 65.34 s). Running BF_MID=209 BF_RC=312 BF_HS=188 BF_SEC=1200 via launcher, session 48004, transcript .local/bf-dec14b/mid209_341.txt. Then test remaining individual cases as logged and verify 201..208 and 210..219. All research commands under mask 3. Hard deadline unchanged 2026-12-15T01:54:35Z. See log for pilot vs verification distinction.

### 19:32 UTC checkpoint

1 h 38 min elapsed and ~6 h 22 min left to 2026-12-15T01:54:35Z. See latest log for midpoint job 48004 and the new proof candidate for all lengths (0<F<1/12). Scratch imports in Trace.lean, NormGap.lean and Tiny.lean, compile in that order. Theorem is not yet verified. Continue the finite proof and the analytic argument on this one problem.

### 19:48 UTC checkpoint

1 h 54 min elapsed, about 6 h 06 min to the session deadline 2026-12-15T01:54:35Z. Awake active. No heavy jobs. Read latest log: multiplier theorem formally verified (trace.md and Proof.lean) and extension through 219 documented (range219.md). Main unresolved families and statement in problem.md. Next test a new mathematical obstruction to the unbounded four-run problem, or genuinely new restrictions at 220. Do not label 220 or larger general intervals solved on the basis of the multiplier check. Continue Boomerang Fractions only.

### 19:53 UTC checkpoint

About 2 h elapsed and 6 h left until 2026-12-15T01:54:35Z. Last log summarizes new square-divisibility candidate. Prior progress preserved incl. all-length proof through 219 and TraceBounds. New scratch can use earlier Proof.olean for basic value and Projection definitions. One research problem only.

### 20:00 UTC checkpoint

2 h 06 min elapsed. 5 h 54 min left until 2026-12-15T01:54:35Z. Awake active. No heavy jobs. Latest canonical Proof.lean adds the verified adjacent-square theorem. See adjacent.md and trace.md, plus range219.md and the 19:48 log for the finite result and next obstacles. Consider the continuant minimum-valuation matching expansion. Scratch cache Proof.olean under .local/bf-dec14b predates TraceBounds and Adjacent, rebuild it before importing Proof in a new scratch which needs them.

### 20:08 UTC checkpoint

Elapsed 2 h 14 min, ~5 h 46 min left, deadline 2026-12-15T01:54:35Z. Wide.lean scratch for 4N≥s² awaits tests. BF_GPU=10000000 BF_WIDE=1 BF_FROM=2 BF_SEC=1200 BF_CHUNK=150000000 BF_SAVE=1 via .\lab.cmd Run oeis-a256174 reached s=9.7 million. Check .local/bf-dec14b/wide10.txt and corresponding jsonl before any restart. Awake active. Plan independent BF_CUBE=10000000 BF_WIDE=1 BF_SEC=2400 BF_SAVE=1 after small controls and checking the proof. Then investigate length-constrained multiplier enumeration. Compare #print and #print axioms of band, interval when integrating.

### 20:18 UTC checkpoint

2 h 24 min elapsed, ~5 h 36 min left, deadline 2026-12-15T01:54:35Z. BF_CUBE=10000000 BF_WIDE=1 BF_SEC=2400 BF_SAVE=1 via .\lab.cmd Run oeis-a256174 running, see .local/bf-dec14b/widecube10.txt. Check both wide files and final counts, run .\lab.cmd Verify oeis-a256174 on the integrated Wide proof, finalize wide.md. See 20:18 log for the first BF_MEET=300 BF_FROM=201 BF_K=10 pilot and proposed four-missing-run completion. Next controls BF_HASH_MEET=300 BF_FROM=201 BF_K=10 BF_SEC=60 and larger BF_MEET=100000 BF_FROM=220 BF_K=10 BF_SEC=600 BF_SAVE=1. All experiments in fresh masked shells. No external submissions.

### 20:35 UTC checkpoint

About 2 h 40 min elapsed, 5 h 20 min left until 2026-12-15T01:54:35Z. Awake active. Latest Lean project verification at 20:28, 48 clean axiom reports, Proof.lean SHA256 BC44F28A6DBCA84D2C357520435D66937517BB76357A82193AA61BB38480BD4B. See [wide.md](wide.md), [recovery.md](recovery.md), [range219.md](range219.md). New 12-run multiplier envelopes through 100000 agree exactly after TraceBounds.growth. Last log gives the 7644 k=10 job and BF_FIVE_CUTS restart. Use the checked rows in meet-12-220-100000.jsonl and hash-12-220-100000.jsonl for a reproducible independent verification up to K=10. Need verifier for all remaining candidates and bounded.md before calling the range proved. Larger k keep pending. No other problem active.

### 20:41 UTC checkpoint

Elapsed 2 h 47 min, ~5 h 13 min until 2026-12-15T01:54:35Z. No active heavy jobs. Awake active. All work through K=10 B≤100,000 verified outside Lean in bounded.md. See log 20:28 for Lean SHA256 and wide.md for K=4 result. Next focus on B=220, consult the 19:48 and 20:41 log entries. Pilot BF_PEAK=220 BF_PRIME=17 BF_LS=157 BF_HS=157 BF_WINDOW=1 via .\lab.cmd Run oeis-a256174 had too many small integral products. Reopen with changed bounds only. Other campaigns paused.

### 21:05 UTC checkpoint

3 h 10 min elapsed, 4 h 49 until 2026-12-15T01:54:35Z. Awake active. All findings at 20:41 stand. See log.md 20:41 onward and [path.md](path.md). Streaming 170 job in .local/bf-dec14b/net220-170.txt with PID 28372, mask 3, limit 1800 s. Commands and next steps at 21:05 in log. No final verdict at B=220 yet. The previous 08:52 UTC campaign is separate.

### 21:16 UTC checkpoint

3 h 21 elapsed, 4 h 38 until 2026-12-15T01:54:35Z. Awake active. All-length exclusions through 219 and also 221 through 229. Subtotal 196 at B=220 still pending. See log 21:05–21:16 for new Window.cs options, first hits and next CPU multiplier comparison in .local/bf-dec14b/cpu284.txt. No plans for a direct outer streaming pass at 196 given the size estimates. Continue useful proof approaches until the deadline.

### 21:19 UTC checkpoint

Elapsed 3 h 25, 4 h 35 left, same 01:54:35Z deadline. Awake active. No current heavy worker. CPU matched 380 rows 231..284. Active mathematical branch is now cofactor 3 with base 5. See latest log for exact pilots, two-core lemma and next tests. Keep B=220 subtotal 196 open. Last formal results and broad ranges unchanged.

### 21:34 UTC checkpoint

Elapsed 3 h 40 min. ~4 h 20 until fixed deadline 2026-12-15T01:54:35Z. At 3q with q=2^e or 5^e have separate checks of s<2q impossible, pending review and documentation. At 5 the double 11 case has been checked independently for e≥30. See two-block.md and log 21:19 to 21:34. Single 11 rate 2400 underlying verifier running in .local/bf-dec14b/q5rate2400b.txt until about 21:38 UTC. Next variable high-block dyadic method. No other problems active. Check awake at next checkpoint.

### 21:47 UTC checkpoint

3 h 52 elapsed, 4 h 08 until the unchanged 2026-12-15T01:54:35Z deadline. Awake active. [central.md](central.md) now Lean-verified, 51 exact axiom reports at SHA256 48B2FAB50E3C33805D7956C4A1E7346D3FD9C27CDCF0099AD46D9D2DEA446EE2. Pursuing the uniform s≥9q/4 when B or B+1 is 3q, q a prime power, under the shorter-return restrictions. BF_GAPS=64 passed, all 454450 nodes. BF_CO3=2 BF_H=64 BF_RATE=2250 BF_SEC=450 running in .local/bf-dec14b/dyadic11.txt. BF_CO3=5 BF_H=40 BF_RATE=2250 passed all unique rows. Need base 5 double under rate 2250, independent audits and review. See log 21:38 through 21:46. The only outstanding B through 229 is 220. Other campaigns paused.

### 21:59 UTC checkpoint

4 h 04 elapsed, 3 h 56 left to 2026-12-15T01:54:35Z, awake active. See [cofactor-bound.md](cofactor-bound.md) for completed 9q/4 subtotal bound for B or B+1 equal to 3q, q prime power. See log 21:54 to 21:59 for [depth.py](depth.py), extending the [ten-run proof](bounded.md) through B=100000. First attempt BF_DEPTH=all BF_LENGTH=11 BF_CHUNK=300000 BF_SEC=1200 passed ten cases then hit a work guard at B=7644. This case needs finer arithmetic filters. k=12 likewise. Also check other cases. No new general lower bound. Earlier results and deadline unchanged.

### 22:09 UTC checkpoint

4 h 14 elapsed, 3 h 46 left until 2026-12-15T01:54:35Z, awake active. The last four log entries detail the bounded lengths extension. First checks complete on 20/21 eleven-run rows. At 7644 first lengths 1..208 closed in tail11b.txt plus the initial 100 control, then stopped due to inefficient retries. Testing channels.py for the full search with BF_CHANNELS=control followed by BF_CHANNELS=7644/11. k=12 initial depth.py stops at 25640, with 7644 and 44289 also deferred. Full exact audit pending for both lengths. No change to proved ranges.

### 22:16 UTC checkpoint

4 h 22 elapsed, 3 h 38 remaining until 2026-12-15T01:54:35Z, awake active. Key result pending audit is 21/21 eleven-run rows excluded at first pass. See [suffix.md](suffix.md) for the new inequalities, [bounded.md](bounded.md) for previous ten-run result. At B=7644 the normalized GPU recurrence gave 836728, 7, 0 after 6, 7 and 8 cuts (total of table208b.txt and tableAll11.txt). The prime checker already matched the first 208 lengths. Fresh high review under way, then BF_TABLE=channels BF_LENGTH=11 BF_FROM=209 BF_SEC=900 and BF_CHANNELS=all BF_LENGTH=11 BF_SKIP=7644 BF_SEC=360 to complete the audit. For 12 runs, outstanding 7644, 25640, 44289, 66065. See log 22:03–22:16 and reschedule.py. Check last using BF_TABLE=channels BF_LENGTH=12 BF_CASE=66065 BF_DEPTH_TO=6 BF_SEC=450. Keep all work in this campaign with affinity mask 3.

### 22:24 UTC checkpoint

4 h 29 elapsed, 3 h 31 left to unchanged 2026-12-15T01:54:35Z, awake active. The [eleven-run extension](eleven.md) is complete outside Lean. [Length growth](trace.md) Lean-verified in Proof.lean SHA256 89B2242893B8947ABB50F1CE0C171D501599EB4C56F07ABABDFF5751F150CB25. See log at 22:24 for current 12-run search in big66.txt and remaining cases. The old all-length gap B=220 at subtotal 196 persists. No external submissions.

### 22:36 UTC checkpoint

4 h 42 elapsed, 3 h 18 to 2026-12-15T01:54:35Z. Awake active. Work through k=11 complete and recorded in eleven.md. Twelve-run extensions in progress. First pass through 66065 and 25640 closed. 44289 running in full44.txt. 7644/12 starting lengths 1..208 closed in fast208.txt plus the first two earlier controls. After geometry at seven the count is 17691 and none reached eight. See log entries 22:24 to 22:36 for details, CPU mask 3 and exact BF_WHOLE, BF_FAST commands to continue. Other research questions unchanged.

### 22:49 UTC checkpoint

Elapsed 4 h 55, about 3 h 05 until the unchanged 2026-12-15T01:54:35Z deadline. Awake active. 39/40 k=12 rows passed. Whole-number GPU audit matched on 25640,44289,66065. Tally 7644/12 through first lengths 1..236 is 202389,319122,109927 after geometry and zero at eight. BF_FAST=2 BF_FROM=237 BF_TO=700 BF_CHUNK=106040 BF_SEC=1200 next, exact logs 22:41 and 22:48. An independent BF_WHOLE=7644 pass needed for first lengths beyond 2, with time caps. Five runs with cofactor m<=10 checked by BF_FAMILY=10 and BF_AUDIT5=10, local high review pending. See [log.md](log.md) 22:48. Session start 2026-12-14T17:54:35Z. Older 08:52 session is separate. Other general problems unchanged.

### 22:56 UTC checkpoint

Elapsed 5 h 01, about 2 h 59 to the original UTC deadline, awake active. Working on 7644/12 first lengths 237..700 with BF_FAST=2 BF_CHUNK=106040 BF_SEC=1200 in .local/bf-dec14b/fast700.txt (session 23236). Through 536 at last update, zero after eight. Wait for completion before heavy checks. [Five-run cofactor note](five-family.md) has the new m≤10 argument after review by self and independent verifier. Draft new Caps.lean (import Proof) formalizing its finite reduction, including explicit five_cutoff, waiting to compile from cached .local/bf-dec14b/Proof.olean with lake env lean in .local/mathlib. Full project Proof.lean currently SHA256 89B2242893B8947ABB50F1CE0C171D501599EB4C56F07ABABDFF5751F150CB25 verified 52 declarations. When integrating, first check current hash, remove import Proof from the fragment, .\lab.cmd Verify oeis-a256174 from root, inspect new #prints and all axiom reports. Then continue BF_FAST=2 BF_FROM=701 BF_CHUNK=106040 BF_SEC=3600 through 2651, then BF_WHOLE=7644 audit beginning at 3. See log 22:41–22:54 and last note. Pending documentation draft stored as JS strings twelve1 and twelve2.

### 23:03 UTC checkpoint

Start 17:54:35, elapsed 5 h 09, about 2 h 51 until 2026-12-15T01:54:35Z. Lean full file now hash 00FB8DCC0132FFE1D0E027D33B3BB14BF4659911FBD4410D32288DE91DF8A683, 55 reports, see log 23:01. BF_FAST=2 BF_FROM=701 BF_CHUNK=106040 BF_SEC=3600 running via .\lab.cmd Run oeis-a256174 in .local/bf-dec14b/fastAll.txt session 54587 PID 27832 through 760. Earlier through 700 complete as logged at 23:00. Next check BF_WHOLE=7644 BF_FROM=3, guard 4800, and BF_CHANNELS=all BF_LENGTH=12 BF_SKIP=7644,25640,44289,66065 BF_CHUNK=300000 BF_SEC=360. Draft twelve1 and twelve2 in JS store. While waiting, test path.md sixth count lower bound at B=220 s=196 using boundary conditions for the integrated path.

### 23:18 UTC checkpoint

Elapsed 5 h 23, 2 h 37 to original deadline 2026-12-15T01:54:35Z, awake active. BF_FAST session 54587 through 1740, see log 23:18. After this run use BF_FOURCO=23 and BF_FOURCORE=23 each with BF_H=24 BF_SEC=180 via separate .\lab.cmd Run oeis-a256174 jobs. Both tables agree, complete checks pending. Draft four-cofactor.md. Pending fresh review of that calculation, the new D₅ bound at endpoint5.md and the new k=12 arithmetic. For full-width check BF_WHOLE=7644 BF_INDEXED=1 BF_TO=2 BF_SEC=90 control first (5 seventh digits). Then compare BF_FROM=3 BF_TO=208 with 17686, 209..236 with 92236, 237..700 with 68849 and 701..2651 with final geometry count from fastAll.txt. See 23:03 checkpoint for other coverage. No new Lean beyond hash 00FB8DCC... 55 audited declarations.

### 23:40 UTC checkpoint

Elapsed 5 h 45, 2 h 15 to 2026-12-15T01:54:35Z. Active 10291 whole236.txt with BF_WHOLE=7644 BF_INDEXED=1 BF_FROM=209 BF_TO=236 BF_CHUNK=21208 BF_SEC=1800, mask 3. Prior geometry 1..208 matched independently. Total BF_FAST discovery 863234/1374166/423956/0, log 23:20. Verify 237..700 then 701..2651 with BF_WHOLE=7644 BF_INDEXED=1 (expect 68849,245180), and BF_CHANNELS command in 23:03 checkpoint. Current Proof.lean SHA256 00FB8DCC0132FFE1D0E027D33B3BB14BF4659911FBD4410D32288DE91DF8A683. New scratch UnitCap.lean pending compile, see 23:40. Finalized cofactor-four broad result except p=61 in four-cofactor.md and endpoint5.md for δ=18. 61+7 slow even after BP_WEIGHT61 (actual BF_WEIGHT61) guard. Can prove p=61 all e≥24 by limiting row separately, isolate exceptions. Log 23:24 through 23:37. Awake active.

### 23:56 UTC checkpoint · six hours

Start 2026-12-14T17:54:35Z, elapsed 6 h 02, about 1 h 58 to 2026-12-15T01:54:35Z. Awake active. Full Verify unitVerify.txt exit 0 on SHA256 2DEBF7ECE6A6B15D098CB0EEE456B2363B5FBC23FE868B8555D8ACB52136004F, 58 correct reports. See [units.md](units.md). Twelve independent check matched through 700 (178776 after gate). Running session 97458 wholeAll.txt BF_WHOLE=7644 BF_INDEXED=1 BF_FROM=701 BF_SEC=3600. Expect 245180 after seven and zero at eight. After that BF_DEPTH=all BF_LENGTH=12 BF_SKIP=7644,25640,44289,66065 BF_CHUNK=300000 BF_SEC=900, fresh high local critique on fast arithmetic, self-review and finalize twelve.md if successful. Then BF_SIGN61=1 BF_ROWSEC=6 BF_SEC=260 with BF_LIST='+0 -0 +23 -23 ... +11 -11 +9 -9 +8 -8 -10 +4 -4 +3 -3 +2 -2 +1 -1', also −6. Separately BF_SIGN61=2 for completed subset (BF_LIST). Signed exponent 0 means all e≥24. Do not repeat +7 timeout, +5 already passed direct e scan, +6 +10 −5 large-base prime theorem, −7 reserve weights to check, exact notes log 23:24–23:37. The result without p=61 is already recorded. Time remaining can be applied to 19 limiting row or improving 61, and verification of bounded-cofactor proof. Distinguish newest Lean from outside arithmetic and unresolved general B=220. Read log before closing and release awake at deadline.

### 00:12 UTC checkpoint

6 h 18 elapsed, 1 h 42 left to 01:54:35Z. WholeAll independent pass through 1756, same worker as 23:56, await full tally. BF_DEPTH group check after GPU, then fresh high gpt-oss:20b critique and verification. Unit bound merged and audited as of 23:47, SHA256 2DEBF7ECE6A6B15D098CB0EEE456B2363B5FBC23FE868B8555D8ACB52136004F. New uncompiled scratch Parity.lean depends on updated cached Proof.olean. Rebuild via lake env lean (affinity 3) before compiling fragment or verify combined file after reviewing fragment. Audit 6 support drafted. See log 00:03 and 00:12. Prior 23:56 checkpoint remains otherwise current.

### 00:41 UTC checkpoint

Start 2026-12-14T17:54:35Z elapsed 6 h 47 about 1 h 13 left to fixed 2026-12-15T01:54:35Z. Awake active. Completed and documented twelve.md, parity.md including m≤5 six-run check, SHA256 9930D915A91138567995954F276FAC56EE1E35EB038336830C0867BB8C73428C 60 axiom reports. Outstanding refinement of four-cofactor.md at 61. Session 45926 cases61Long.txt on −11, −8 hit 280s guard. Intersect cases61A.txt, cases61B.txt and cases61Long.txt completed lines. They give agreement on all except +6,+7,+10,−5,−7,−8,−11. For +6,+10,−5 other factor is 5 or 3 times a large prime, use Lean prime_power_family with independent certificates. At −7 cost at least 9 times P=(4·61^7−1)/9 required by high block projection on P, forcing contradiction with central 1111, see weight61.txt. Repeat this with direct enumeration of all high blocks of mass up to 8 at that prime and verify remaining boundary high string separately. If successful the family p≥23 will have at most three individual inputs remaining. Keep general conjecture open. See log 00:23–00:41. Consider further advance on p=19 limiting rows and size results for other cofactors. Check clock each step.

### 2026-12-15 01:07 UTC

Original deadline 01:54:35Z. Mask 3 on the 16 logical CPU machine. Awake active. Both independent BF_NINETEEN limit checks have closed, see four-cofactor.md. No active research jobs. Scratch Blocks.lean, BlockFour.lean, BlockFive.lean and BlockSix.lean compiled separately against cached Proof.olean. Verify canonical Proof.lean after integrating without the imports and checking definitions and axioms. Inspect 01:04–01:07 log. Next try the endpoint filter for the block theorem using pair_bound. Keep the open target and earlier bounds unchanged unless verified. Use .\lab.cmd Verify oeis-a256174 with controls, then log and check clock.

### 2026-12-15 01:34 UTC

Elapsed 7 h 39, about 21 min left to 01:54:35Z. Awake active. Full Lean verified (centralVerify.txt, 73 standard reports), then trimmed an extra blank line from Proof.lean. Recheck .\lab.cmd Verify oeis-a256174 before finishing. See continuant.md and prime-bases.md. BF_BASETABLE=12 and BF_BASECHECK=12 done. All work under project root with affinity 3. For 19 at m=4 the limiting grid H=96 passed in both programs. Signed rows ±1..±4 and +5 passed both. Extra rows +6,−7,−27,+30,+67 via BF_CERT19 with opposite factor (base19Other.txt). Review pending. Current worker 16346 PID 7760 nineteenth grid rerun BF_NINETEEN=2 BF_H=60 BF_LIST='+0 -0' BF_SEC=380 log .local/bf-dec14b/nineteen60A.txt. If successful run with version 1 for independent check. Audit exact code coverage, finish four-cofactor.md and problem.md. Never assume these results prove the unrestricted minimum. StopAwake and AwakeStatus on exit.

### 2026-12-15 01:49 UTC · Closeout and next research question

Current session began 2026-12-14 17:54:35 UTC. Deadline 2026-12-15 01:54:35 UTC. Awake active at 01:49. The earlier timestamps at the top are historical. See the [current results](problem.md#current-results--2026-12-15-utc) and [campaign log](log.md). The latest canonical check is shortlistVerify.txt in .local/bf-dec14b. Reproduce from the repository root, in a separate PowerShell per test with the same settings.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='2'
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
.\lab.cmd Verify oeis-a256174
~~~

Require exit zero, inspect the printed definitions and theorems, and confirm all 77 axiom reports read [propext, Classical.choice, Quot.sound]. The last hash is ABE446E5049B512C43F001BB06791121007B7B32A63010CB837167FC8C190659. All formal work from this session is in Proof.lean. The complementary arithmetic proofs are in [twelve.md](twelve.md), [range219.md](range219.md), [wide.md](wide.md), [power-large.md](power-large.md), [base19.md](base19.md), [four-cofactor.md](four-cofactor.md), [prime-bases.md](prime-bases.md), [continuant.md](continuant.md), [five-family.md](five-family.md), [parity.md](parity.md) and [cofactor-bound.md](cofactor-bound.md).

**Main gap.** Neither Target nor ShortReturn is proved. The first unclosed input in the all-length range is 220. Prioritize the subtotal 196, exponent vector (−59,22,−12,−1,13) at 2,5,11,13,17. Reproduce the current fifth-count test with BF_ENDPOINT5=8 and BF_SEC=30 via .\lab.cmd Run oeis-a256174. It removes |d₂|=18. Try a joint bound on D₅ and the centered second time moment of the walk for |d₂|=14 and 16. Check any proposed strengthening against the exact balanced-word counter in endpoint5.py and path_moments.py first. If the row closes, independent verification is still needed for remaining pilot-only exclusions at this B, especially the 170 subtotal in the 20:59–21:11 UTC log. Do not rerun the entire 196 interval join without a substantial reduction of its candidate pairs.

**Alternative family question.** At cofactor four, the three inputs left at base 61 are +7, −8, −11. Earlier unmodified long runs hit their resource limits. At base 19, −5 is the first missing signed code after the small checks. The first middle string 13 reaches a search width of 2,802,238. A useful change would be to bound both nearest light numerators simultaneously at a tied valuation, before trying the first of them. Retain independent exact checks and both closure alternatives. The symmetry of transposition can reduce limiting rows because only the residue and a lower bound on the absolute parameter enter there. It does not identify opposite signs at individual exponents.

No automatic continuation or submissions. Use a new deadline for a new timed request.

### Final calculation · 2026-12-15 01:54 UTC

The two independent implementations completed all eight base-19 limiting patterns at H=58. See [four-cofactor.md](four-cofactor.md) and [base19.md](base19.md). No pending research job. See the previous entry for exact commands, current formal evidence and recommended mathematical next steps. The session closes at 01:54:35 UTC.

### 2026-12-15 02:49:20 UTC · 0h 0m elapsed, 4h 59m remaining

New five-hour session for oeis-a256174 only. Start 2026-12-15T02:48:34Z, duration 18000 seconds, deadline 2026-12-15T07:48:34Z. Prior deadline expired. Read the project workflow, guide, current campaign and latest handoff. Awake active PID 17076. No prior Python/Lean jobs. 16 logical processors, RTX 5080, shell and descendants pinned to mask 15 or a subset, LEAN_NUM_THREADS=2, nested pools capped at 1. Check, Local and ollama list passed (gpt-oss:20b installed). Full Test in progress. Start by reviewing B=220 at s=196 and reproducing the endpoint calculation. Negation remains a first-add word returning at length at most 2B+1 for some positive B. No uploads or paid work.


### 2026-12-15 02:57:46 UTC · 0h 9m elapsed, 4h 50m remaining

B=220 s=196 dyadic cost pilot. BF_NET=220 BF_PRIME=13 BF_LS=196 BF_HS=196 BF_WINDOW=1 BF_BOTH=1 BF_PREP=1 BF_CAPS=1 BF_DYADIC=1 BF_SEC=180 via .\lab.cmd Run oeis-a256174 exit 0. Added optional diagnostics in Window.cs. Small net cost limit 133 yields 218742 integral words of maximum possible dyadic change (sum of digit bounds) 44. Even two cheap pieces could reach 59, so no exclusion by that test. .local/bf-dec15/dya1.txt. New cyclic reduction idea: trace of symmetric run product is L+(-1)^k/L, hence its p-adic valuation at a nonzero exponent n is -|n|. Combining two lights across a resonant gap on a circle preserves the trace. With all gaps nonresonant, its negative valuation is exactly the number of surviving lights. For general powers clear minimal denominators, the leading trace mod p is the product of normalized light coefficients and high-block continuants. If the sum of denominator costs exceeds |n| this forces a cyclic high block with vanishing continuant. Test with exhaustive controls, explore formalization. No proof yet.

Four-run branch for the open short leaf. Extend the existing stronger primitive test on 10,000,001 through 30,000,000 for rational returns with 4|N|≥s², checking for any new square in the wider nearest-integer band. Verify independently with the inner-run loop, keeping only new subtotals and starting x above 7,000,000. Review candidates directly if they occur. Reviewed gpu_band.py, cube.py and band_cuda.py. 5080 3%, 2650 MiB before pilot, system load 1%. BF_GPU=30000000 BF_FROM=29999981 BF_WIDE=1 BF_CHUNK=150000000 BF_SEC=30 exit 0. 132876491 tests, zero survivors. Exact controls returned 186286 with two hits and 128042 with none, GPU 0.0011 and 0.0001 s versus CPU 0.0831 and 0.1909 s, large indices passed. Next same BF_GPU with BF_FROM=10000001 BF_SAVE=1 BF_SEC=5400 via .\lab.cmd Run oeis-a256174. Reserve mask 12 on 16 logical CPUs for this worker and 3 for all other processes combined. No other GPU job. CPU audit 230 single-core PID 7664 mask 3 session 69384. Deadline 2026-12-15T07:48:34Z.


### 2026-12-15 03:04:21 UTC · 0h 15m elapsed, 4h 44m remaining

New scratch results. First build exit 0 with 77 standard reports. Scratch Cyclic.lean initially failed in the termination proof of locate, causing sorryAx. Retaining the equation hs for the light split and rewriting the length with hs fixed this. Second compile exit 0 with standard reports on both Cyclic.trace_block and Cyclic.return_block, printed statements inspected. Require canonical integration after review. The result uses the scaled integral matrices norm q T, trace divisible by p, any light as a cut. It yields a nonempty contiguous q-high string on the complement with p dividing its top-left coefficient. For a scaled equal row sum u≠0 it suffices that p|u and pu divides the square of the product of off-diagonal entries. BF_CYCLIC=6 BF_SEC=60 via .\lab.cmd Run oeis-a256174 (cyclic.py) compared the leading trace product to exact integer matrices on 183540 words, 65140 poles, 78 returns, exit 0. Pending high local review of the further arithmetic applications after the GPU job. At 230 the cached list has 1928 rows and 1325 pass the old cost test. A first exploration of cyclic fees gave 701 left, but these figures need a careful proof of the discount (a pole crossing the original endpoints need not have separate parity bounds). Next independent midpoint runs using the old verified charges first. End 2026-12-15T07:48:34Z. CPU 230 session 69384 and GPU band30 session 26960, through s=14100000. Check .local/bf-dec15/*.txt for logs.


### 2026-12-15 03:12:40 UTC · 0h 24m elapsed, 4h 35m remaining

Rechecked source through https://api.github.com/repos/lefttosolve2/open-math-agents/contents/ for statements/oeis-a256174.lean (cecf2a95724b4f8bb261adc9b1c283b2bb542b69) and reductions/oeis-a256174.R1.H2.R1.lean (439d7c535be9bca9dbd30eeec32fe655d2385ae3). Both byte-identical to prior snapshots. No remote code executed.

BF_PEAK=230 cross-check of all four aggregate bands (0..250,251..315,316..345,346..380) gave 0,1,1,0 undecided respectively. BF_WINDOW=1 BF_LS=BF_HS=158,189,210,215 separately with BF_SIGNED=1,-1,-7,30 respectively cleared all four. p230*.txt, including prior replays. B=230 now has two checks subject to final coverage review.

BF_MID=<B> BF_SEC=80 across each nonempty cache batch 231..284 (from prior CPU/GPU matched tables) cleared 231 234 236 237 246 252 253 254 258 259 260 264 265 266 273 279 284. Initial 245 and 275 rejected by core-not-biggest guard, 272 by three separators guard. Diagnostic log command used invalid brace expansion once, no effect. At 245 and 275 the only larger prime power has product with the core larger than B, so no overlapping digit. Middle.cs now permits this disjoint case. BF_MID=245 exit 0. BF_MID=275 BF_EC=370 exit 0, 32 survivors excluded, 5 above cap left for individual tests. At 272 band 0..268 complete, 16 excluded. Session 66924, m272b.txt running BF_RC=269 BF_EC=302 BF_SEC=360 then m272c.txt BF_RC=303 BF_EC=334 BF_SEC=600. Seven above 334, see records in batch.rows. Mask 3 on CPU jobs. First four-run sweep session 26960 mask 12 through s=18,300,000, no further exact square yet. Original fixed deadline 2026-12-15T07:48:34Z. New cyclic proof in .local/bf-dec15/Cyclic.lean scratch. Next independent checks for range, pending arithmetic, and push at 220. No general claim.


### 2026-12-15 03:26:03 UTC · 0h 37m elapsed, 4h 22m remaining

B=272 BF_MID=272 BF_RC=303 BF_EC=334 BF_SEC=600 stopped on the midpoint time limit after 663420928 attempts and 188496832 products at 570 s. No exclusion from this batch. The previous 21 in two bands are clear in the midpoint pass. All ten BF_PEAK cross-checks with BF_SEC=240 for 231,234,245,246,258,259,260,264,279,252 completed with zero undecided (12,7,1,1,3,12,19,5,50,30 respectively). Thus 230..271 have passed independent tests, subject to review of coverage. Next switch 272 to net pricing before considering any larger run. For 275 try individual checks on the five cases above 370, with stronger power costs if necessary. No need to consume the 272c iteration budget again unchanged. GPU pid 9024 through 23,300,000. UTC deadline unchanged 2026-12-15T07:48:34Z.


### 2026-12-15 03:33:40 UTC · 0h 45m elapsed, 4h 14m remaining

B=275 checked through all lengths computationally, pending review. BF_MID=275 BF_EC=370 handled 32. At BF_RC=371 BF_LS=BF_HS in 231,232,233,247,258 the three-gap guard rejected s=247, the others passed (258 in 52 s). The new BF_CYCLIC_FEE=1 at that singleton uses 76 for 25 by the cyclic gap argument and a payment of 4 on multiples of 5 other than 25-highs. Now 91+3*132>465 and the midpoint pass completed in 0.22 s, 8402 products. BF_PEAK=275 with the same groups and BF_WINDOW=1 for the five singletons finished with zero undecided, using original charges only. Session 6583 also checked BF_PEAK=272 with BF_EC=268 and BF_RC=269 BF_EC=302 (16 and 5 rows). Completed all checks for 273..284 pending review. For 272 use BF_NET=272 BF_PRIME=17 BF_CYCLIC_FEE=1 BF_LS=BF_HS=s BF_SIGNED=n BF_WINDOW=1 via .\lab.cmd Run oeis-a256174. New allocation on all digits (Window.cs and cyclic.py). BF_CYCLIC=6 passed 183540 controls again and verified cyclic prices for 3,7,13,16 at B=272 and 25 at B=275 by exhaustive cheaper continuants. BF_PREP=1 BF_NODES=900000 on 17 remaining rows succeeded on 15, small table guard on 237 and 243. No conclusions from preparation. Now running ten C=303..334 singletons serially at BF_SEC=360 under mask 3, logs .local/bf-dec15/w272_*.txt. GPU mask 12 at s=26.1M, 58 C, 200 W. Next review 275 and cyclic claim plus replay on offline model, independent GPU controls then main cube. Deadline 07:48:34 UTC.


### 2026-12-15 03:42:27 UTC · 0h 53m elapsed, 4h 6m remaining

Eight of the ten C=303..334 Window singleton checks at 272 passed (202,203,207 with -84,209,211 both,213,217). At s=215 n=-27 the cyclic-only Window run timed out at 360 s after 422835893 joins at 330 s. 219 with -71 running. Do not repeat 215 without the new bounds. New BF_TIGHT=1 prorates equality payments and denies closed nonvanishing gaps their pole credit. See cyclic.md. New run-count bound in arc.md on centered energy and area for the unfinished portion of any contiguous whole-run interval, with BF_RUN_ARC=1 in Window and Middle on singleton rows. BF_ARC=8 exit 0, 17576 balanced words, 2199618 subwords and 766340 whole-run intervals passed. For the new midpoint test with BF_CYCLIC_FEE=1 on B=272, also use that a pure separator's mass is a multiple of p strictly greater than its minimum net excess. The relaxed small-gap guard follows. Planned .\lab.cmd Run oeis-a256174 at BF_NET=272 BF_PRIME=17 BF_SIGNED=-27 BF_LS=215 BF_HS=215 BF_CYCLIC_FEE=1 BF_WINDOW=1 BF_RUN_ARC=1 BF_TIGHT=1 BF_SEC=480. Higher-moment experiment from path.md with endpoint5.case, including periodic variance estimates, did not eliminate any entire additional row. At 237 it rejects only delta=19 by the existing endpoint bound. Simultaneous D5 and D6 baseline residuals approximately cancel in the leading d3 term, no improvement yet. Brief four-run gcd investigation recovered the known square divisor only. Direct CPU control gpu_band.direct(1001,2000,1) = (331461,[(1160,1025,656)]). GPU primary reached s=28.8M at 200 W and 58 C. Next check completion then use review.py (mask 12, high offline) followed by split GPU test and independent cube search. Time limit remains 07:48:34 UTC.


### 2026-12-15 03:52:47 UTC · 1h 4m elapsed, 3h 55m remaining

Primary BF_GPU=30000000 BF_FROM=10000001 BF_WIDE=1 BF_SAVE=1 BF_CHUNK=150000000 BF_SEC=5400 finished exit 0 in 2902.63 s. gpu-band-1-10000001-30000000.jsonl 200 contiguous intervals, 88584343401249 candidates, 20302 exact Python tests and zero square hits. SHA256 b5df4379b7caa70571890f2bc8ab1f16703791c21293775a1f3359ad0525abcb. BF_CUBE=2000 BF_MIN_S=1001 BF_WIDE=1 BF_SEC=60 passed all split controls and reproduced 331461 and (1160,1025,656). Next launch on mask 12 BF_CUBE=30000000 BF_MIN_S=10000001 BF_WIDE=1 BF_SAVE=1 BF_SEC=13000 via .\lab.cmd Run oeis-a256174 then BF_AUDIT_WIDE=30000000. Available 14100 s.
Window 272 s=219 n=-71 timed out 360 s at >425M joins. With BF_RUN_ARC=1 BF_TIGHT=1 and cyclic fees s=215 n=-27 and 219 n=-71 cleared in 55.8 s and 145.5 s, 76722061 and 193013338 joins. Thus 31 of 38 rows clear in streaming, only 21 independently confirmed so far. Tight preparation at 207 n=-31, 220, 224 both, 230, 237 passed (max 270636 nodes), 243 still reached 900000 nodes. BF_CYCLIC=6 adds 275335 split controls checking subadditivity.
Offline high gpt-oss:20b fresh calls (mask 12). Cyclic and Trace reviews reached 14000 tokens each without final response. Self-review: a light diagonal coefficient is invertible after cancellation, p divides off-diagonals, and trace terms factor at every light. Zero trace forces maximal high gap. Strict d forces both divisibilities. At 275 the maximum powers can share r only as explicitly charged, verified digitwise. Strengthened both Lean statements to require a maximal gap in .local/bf-dec15/CyclicMax.lean, compiled and reports standard axioms, integration pending. Peak review objected to skip condition, integrality, cost bound, paths, knapsack and rational dedup. Resolved in range271.md. The number of outside runs is necessary by triangle inequality, integrality only used on integral pieces, and dedup is digit tuples. Tight review alleged 2a>a+a for [4,4,2]|[2,4,4] and invented a middle high at [2,2]. Both fragments keep their boundary highs, equality holds. Every split either keeps a credited group whole or creates two boundary pieces. Arc review reached 14000 tokens. Separate check: signs split into at most three strings including wrap, forced traversals integrate over both intervals with multiplicity, clipping monotone for 0<=H<=R, endpoints can have either sign. 766340 numerical controls in prior checkpoint. No proof evidence from the model alone. Next integrate Lean and use individual BF_MID=272 BF_RUN_ARC=1 BF_CYCLIC_FEE=1 singleton inputs. Deadline unchanged 07:48:34 UTC.


### 2026-12-15 03:55:38 UTC · 1h 7m elapsed, 3h 52m remaining

Lean-verified Boomerang.Projection.Cyclic.trace_block and return_block. Strengthened the scratch result to require adjacent lights on both sides (or the cut light) and integrated in Proof.lean SHA256 9295613D776EEA8815080F225E40236BA7BB4A29C93391F54602DDD90BA77B2E. .\lab.cmd Verify oeis-a256174 mask 3 exited 0. Inspected both exact #print outputs, definitions tr, scale, pole and the full set of 79 standard axiom reports [propext, Classical.choice, Quot.sound] in .local/bf-dec15/verifiedCyclic.txt. No warnings, errors or sorryAx. This concerns the integer trace test and sufficient divisibility condition only. BF_RANGE_CHECKS=284 exit 0 confirms 2308 rows and 1540 charged survivors including 272. Added the justification in range271.md and updated problem.md for 230..271 and 273..284. No universal lower bound. GPU cube30 mask 12 session 54449 reached x=9300000. .\lab.cmd Run oeis-a256174 BF_MID=272 BF_LS=BF_HS=s BF_SIGNED=n BF_CYCLIC_FEE=1 BF_RUN_ARC=1 BF_SEC=540, independent check of 10 C=303..334 cases in session 67654. The first five passed, rest pending.


### 2026-12-15 04:05:36 UTC · 1h 17m elapsed, 3h 42m remaining

Independent midpoint batch through the first nine C=303..334 rows successful including 215 in 263.11 s. Last row at 219 still pending with 24702365 products at 210 s. CPU PID 22164 mask 3 ~306 MB, RTX 5080 PID 11816 mask 12 ~199 MB, 194 W at ~57 C, cube30 through x=12600000. Added optional BF_WIDTH=1 in conjunction with BF_RUN_ARC=1. New area-energy limit using both attained extrema of a complement with a minimum number of runs. Derivation and reproduction in arc.md. BF_ARC=8 passed including the width check on 766340 run intervals, external critique pending after GPU. Prepared BF_NET=220 BF_PRIME=13 BF_LS=196 BF_HS=196 BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_WINDOW=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_PREP=1 BF_DYADIC=1 BF_SEC=240 for a new threshold test. Initial 220 price failed on 22 (assigned 21+1 exceeding 21). Reducing class 2 at 11 to 20 allowed price 51 via (9,2),(6,1,2),(2,5,1) or reversals. Increased classes 5,6,9 by one. BF_CYCLIC=6 now passed every cap and potential pole string, minimum fees 4,16,52,32, total 104, up from 95. No conclusions yet on 196. Remaining B=272 streaming rows 207/-31,220/34,224/-10,224/-63,230/32,237/-60 and 243/-18. Next try BF_NET=272 BF_PRIME=17 with the same tight settings and BF_SIGNED, no preparation. CPU cover for 286..300 remains a useful alternative. UTC limit 07:48:34.


### 2026-12-15 04:15:43 UTC · 1h 27m elapsed, 3h 32m remaining

B=272 s=219 n=-71 midpoint incomplete at 540 s (68507918 products after 510 s). The corresponding tightened streaming pass already cleared this row. For the second implementation try BF_WIDTH=1 plus a different allocation, or extend using a sharper separator reserve. At B=220 the cyclic fee pilot at 196 succeeded in 5.7 s, still 199717 I and 1469994 P and at least 46 billion potential small joins, no conclusion. Under mask 3 in session 52964 with BF_NET=272 BF_PRIME=17 BF_LS=BF_HS=s BF_SIGNED=n BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_WINDOW=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_SEC=900, the first three full runs 224/-63 (0.8 s),230/32 (3.2 s),207/-31 (164.7 s) each report zero undecided. Running 220/34, followed by 224/-10, 237/-60 and 243/-18 preparation only. CPU PID 28588 261 MB; GPU PID 11816 mask 12 194 W at 57 C, reached x=15200000 in cube30. Explored harmonic upper and bang-bang lower D5 bounds at s=196, no immediate contradiction for 14 and 16. Next investigate excess costs for incomplete high gaps and outside pieces. Deadline 07:48:34 UTC.


### 2026-12-15 04:25:23 UTC · 1h 36m elapsed, 3h 23m remaining

The 272 s=220,n=34 streaming row cleared with BF_WIDTH=1 in 621.7 s and 1114841150 joins, 7674308 accepted. The 224/-10 row is running in session 52964, followed by 237 and 243 preparation. GPU 54449 through x=17300000. Added BF_COMPACT=1 to Window.cs. Store area, energy, height, centered time moment and matrix residues modulo p^2, check a subset of the geometry on the aggregate before constructing the digit string or exact matrix. Passing words still get the original full test. At 224/-63 and 230/32 repeated for equivalence with BF_NET=272 BF_PRIME=17 BF_WINDOW=1 BF_LS=BF_HS=s BF_SIGNED=n BF_RUN_ARC=1 BF_WIDTH=1 BF_TIGHT=1 BF_CYCLIC_FEE=1 BF_COMPACT=1 BF_SEC=30. Both pass and match every reported final count except fewer expensive offers, and the same atom and end cost lists, 0.4 and 1.2 s. Investigated exceptional +7,-8,-11 at 61 under 2 s guard for three_fast.test of I1111 (approx 170k-205k nodes each, incomplete). Factor for +7 suggests demanding a mandatory high string at 32651873621 simultaneously but no exclusion; other two do not have a similarly large prime factor. A simple reassignment of clipped charges to the short pole strings at 220 is unlikely to save enough without more structural pruning. Planned independent midpoint rechecks via BF_WIDTH=1 and alternative cost assignment. Time still to 07:48:34 UTC.


### 2026-12-15 04:34:57 UTC · 1h 46m elapsed, 3h 13m remaining

BF_NET=272 with the tight cyclic and width settings reached 37/38 streaming exclusions. 224/-10 in 72.2 s, 237/-60 in 537.5 s (4214346433 joins). 243/-18 prep failed the three million node storage guard. Independent BF_MID=272 cleared 30/38. Started a serial check with BF_MID=272 BF_LS=BF_HS=s BF_SIGNED=n BF_CYCLIC_FEE=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_SINGLE=1, BF_SEC=900 for 224/-63,230/32,207/-31,224/-10, BF_SEC=1080 for 219/-71 and BF_SEC=1500 for 220/34 and 237/-60. Logs im272_* in .local/bf-dec15. BF_SINGLE denies full discounts on internal isolated highs not divisible by pq, keeping prorated equality credit. Triple guard uses k>=|n17|+10 for three adjacent separators in an integral atom (at least four lights and two runs per pure pole since 17^2>s), raising the 7 price at s=220. A preliminary hand computation of endpoint prices used y'=x instead of T*x. Corrected before use, 13 endpoint at 243 needs at least (26,26) for a 2-digit solution. New scratch Lean .local/bf-dec15/Price.lean proves a scaled divisibility lemma and special q=25 pole has at least 19 charge units of 4 each, first build exit 0 with deprecation and unused tactic warnings, normalized eigenvalue application still to do. GPU through x=19200000. Deadline stays 07:48:34 UTC.


### 2026-12-15 04:44:56 UTC · 1h 56m elapsed, 3h 3m remaining

Cyclic price formalization. In .local/bf-dec15/PriceGen.lean generalized the proof to arbitrary p^e, either sign of a multiplier exponent, and digit prices in integer units. Initial trace_of_numerator linear combination had the wrong sign on hd', corrected it and removed earlier warnings. Final scratch build exit 0, no diagnostics, three #print reports standard subsets. Added cost_bound, price275 and allocation275 to Proof.lean hash 3E933A97F56993C606F285024D51089936886D138E3ABEFEA881D5D0F65DD74C. Full .\lab.cmd Verify oeis-a256174 pending, no final verification claim for these yet. CPU independent BF_MID=272 with BF_SINGLE=1 BF_WIDTH=1 now clears 224/-63 (1.63 s), 230/32 (9.16 s), 219/-71 (423.40 s), bringing midpoint to 33/38. Next 207/-31 then 224/-10, 220/34 and 237/-60 in session 31607. New split BF_MIN_K and BF_MAX_K in window_check.py. At B=272 s=243 n=-18 adding BF_COMPACT=1 BF_PREP=1 BF_NODES=1600000 to the streaming setup, 55..60 fits at 751967 nodes. 52..54 exceeds 1600000 nodes. No exclusions from preparation. Consider stronger 13 endpoint charge when k=52 or 53. GPU through x=20900000, 57 C, 193 W. Both heavy tasks on masks 3 and 12. Deadline 07:48:34 UTC.


### 2026-12-15 04:53:37 UTC · 2h 5m elapsed, 2h 54m remaining

Independent midpoint 207/-31 and 224/-10 passed. Current 272 totals 35/38 confirmed by both, 37/38 streaming. Midpoint 220/34 active, 237/-60 next. Added case272.md table and the 13-adic argument ruling out k=51 at 243. In that row a 13-gain is required on all but at most k-50 digits counted with double charge on decreases. A first high that can align is at least 104, exceeding the 102 endpoint cap. At k<=53 at least two initial highs are forced, and their vanishing boundary scalar costs >=48. New BF_EARLY13=1 for BF_MIN_K=52 BF_MAX_K=53, adjusting the fee at 39. BF_CYCLIC=6 passed all finite price checks. With BF_NET=272 BF_SIGNED=-18 BF_LS=243 BF_HS=243 BF_PRIME=17 BF_TIGHT=1 BF_WINDOW=1 BF_CYCLIC_FEE=1 BF_COMPACT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_NODES=1700000 BF_PREP=1 and BF_SEC=60 via .\lab.cmd Run oeis-a256174, the new split 52..53 fits at 593005 objects. BF_MIN_K=54 BF_MAX_K=54 without BF_EARLY13 fits at 1062755. 55..60 fits at 751967. These are preparation only. For the optional interval 286..300 exploratory mid.collect found 4,41,29 charged rows at 286,299,300 and zero at other inputs, CPU verification of 137 cache rows still needed. GPU mask 12 through x=22700000. Main Verify pending for PriceGen. Deadline unchanged 07:48:34 UTC.


### 2026-12-15 05:06:10 UTC · 2h 17m elapsed, 2h 42m remaining

Lean-verified Cyclic.cost_bound, price275 and allocation275 in Boomerang.Projection in Proof.lean SHA256 3E933A97F56993C606F285024D51089936886D138E3ABEFEA881D5D0F65DD74C. .\lab.cmd Verify oeis-a256174 mask 3 completed exit 0. Checked exact #print outputs, definitions and all 82 reports in .local/bf-dec15/verifiedPrice.txt. 81 depend on [propext, Classical.choice, Quot.sound], allocation275 on [propext, Quot.sound], no errors, warnings or sorryAx. Cyclic price bound covers both signs. No claim for complete enumerations in Lean. At 272 independent midpoint cleared 220/+34 in 615.75 s, now 36 confirmed, 37 streaming. 237/-60 hit the 2000000 side-pair storage guard. Added optional BF_SIDE=1 to Middle.cs to restrict by total length using the requirement that a pivot of mass>s must have at least two lights and a pure vanishing high block (>=2 digits at 17). Index pairs by length then rate. Recheck planned with this option. Current CPU 62852 is BF_CHECK_BOX=300 BF_FROM=286 BF_SEC=600 and BF_MID/BF_PEAK at 286,300,299. GPU 54449 through x=26100000. Deadline remains 07:48:34 UTC.


### 2026-12-15 05:17:11 UTC · 2h 28m elapsed, 2h 31m remaining

GPU complete. The independent BF_CUBE=30000000 BF_MIN_S=10000001 run took 4676.29 s, exit 0. cube-wide-10000001-30000000.jsonl SHA256 8dea8cd3ca22a65616a37288524ae3f43ddcc545f3d37ea2e1979ba5f126f755. 88584343401249 new candidates matched the subtotal pass, 160 exact tests, zero new squares. BF_AUDIT_WIDE=30000000 exit 0 verified four logs, 99657377056548 candidates per enumeration combined and only the two controls. See wide.md and problem.md. Informal computational proof through primitive s=30000000, thus through B=30000001 for <=4 runs. Local high review via review.py on mask 12 for width geometry, optimization, 13 endpoint, short trace each hit 14000 token response cap without completed text. Self-review for width: after compulsory crossings on [c-w/2,c+w/2] with endpoints +/-v/2, extreme mixture gives energy expression in arc.md. Coefficient in c after centering is 12(R+v)(m-v)>=0. Clipping penalty difference <=12(m-v)(w-v)t; G' in clipped range is 12F(Mw+Q). Confirmed signs and boundary cases including R=0. Early 13 proof checked separately in case272.md, no leading drop possible with three deficit units and all r<169; checked all short high pairs/triples. Cyclic trace and cost statements now checked by Lean above.
BF_CHECK_BOX=300 BF_FROM=286 matched all 137 cached candidates in 13.06 s. Both BF_MID and BF_PEAK at 286 and 300 passed with 4 and 29 survivors. At 299 both aggregate runs timed out after 240 s guard, no conclusion. Plan split 299 by excess and individual high cases. Next BF_MID=272 BF_LS=237 BF_HS=237 BF_SIGNED=-60 BF_SIDE=1 BF_SINGLE=1 BF_WIDTH=1 BF_RUN_ARC=1 BF_CYCLIC_FEE=1 BF_SEC=1800 via .\lab.cmd Run oeis-a256174. No GPU job presently active. Deadline 07:48:34 UTC.


### 2026-12-15 05:23:36 UTC · 2h 35m elapsed, 2h 24m remaining

237/-60 BF_SIDE=1 made it past the side storage guard, 44576 small resonances and 248801 side pairs. Halted on path storage. Added BF_DOMINANT=1 in Middle.cs to follow a single climb to the required absolute height from the sign-appropriate endpoint and avoid storing heads that cannot precede an integral tail of mass >s with enough gain digits left. BF_NEAR7=1 in Window.cs is a separate experiment for 243/-18, following the negative 17 climb and computing the exact budget 2j-v7(gcd(x,y)) on the scaled negative vector after j runs. Tests pending.
GPU mask 12 worker 51696 on RTX 5080 is BF_GPU=40000000 BF_FROM=30000001 BF_WIDE=1 BF_SAVE=1 BF_CHUNK=150000000 BF_SEC=3900 via .\lab.cmd Run oeis-a256174. Large controls passed, 30.9M covered. Next BF_CUBE=40000000 BF_MIN_S=30000001 BF_WIDE=1 BF_SAVE=1 and BF_SEC capped by deadline 07:48:34 UTC. Reviewed bounds for cube.py MAX increase, including control cases and signed residue products. Generalized audit_wide.py and range_checks.py. At 299 BF_EC=381 cleared 36/41 under both BF_PEAK and BF_MID. BF_RC=382 BF_EC=427 selects two rows. BF_MID timed out after 145s, BF_PEAK still active in session 82522. Next split 230/+14 and 256/-20; higher three are 249/-35, 251/-20 and 258/+18. Also queue BF_RANGE_CHECKS=300 BF_FROM=286, 237 dominant replay and the 243 near7 pilot at 52..53. The 220/196 direct comparison of D5 and D6 shape terms gave inconclusive values, e.g. 590982749 vs at least 587572405 for |d2|=14 from the mean squared.


### 2026-12-15 05:29:43 UTC · 2h 41m elapsed, 2h 18m remaining

BF_PEAK=299 with BF_RC=382 BF_EC=427 also timed out at 145s. New BF_RANGE_CHECKS=300 BF_FROM=286 BF_SEC=120 passed, 137 original and 74 consistent after prices. Updated range271.md and problem.md for 286..298 and 300. Sequence 49404 CPU mask 3 started with this check and the 237 dominant check (BF_MID=272 BF_LS=237 BF_HS=237 BF_SIGNED=-60 BF_CYCLIC_FEE=1 BF_SINGLE=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_SIDE=1 BF_DOMINANT=1 BF_SEC=950), 779637 retained, reached 22,299,521 products after 240 s. Next in sequence BF_NET=272 BF_PRIME=17 BF_SIGNED=-18 BF_LS=243 BF_HS=243 BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_WINDOW=1 BF_COMPACT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_MIN_K=52 BF_MAX_K=53 BF_EARLY13=1 BF_NEAR7=1 BF_SEC=255. Then 299 at 230 and 256 separately with BF_LS=BF_HS and BF_RC=382, for BF_MID use BF_DOMINANT=1 BF_RUN_ARC=1 BF_WIDTH=1, for BF_PEAK use BF_WINDOW=1, BF_SEC=270, via .\lab.cmd Run oeis-a256174. GPU worker 51696 covered 32.6M. Deadline 07:48:34 UTC.
Exploratory original moments.refined on 220/196 and 272/237,243 manually stopped after more than 180s CPU without output. Replacing by a sparse floating pilot (step 211 in D6, 14 in D5, nonnegative j) shows many apparent rank survivors on 220/196, including j=0..708 at delta=14, j=0..482 at 16. These are samples only. A signed fourth path identity and stronger bounds on the variance of the primitive might further narrow j.


### 2026-12-15 05:39:33 UTC · 2h 50m elapsed, 2h 9m remaining

BF_AUDIT_MOMENT6=1 BF_SEC=60 passed via .\lab.cmd Run oeis-a256174 mask 3. audit_moment6.py checks the Machin bound and recomputes Q from D4, comparison as scaled integer/rational inequalities. All 8997 rows and 14116 tuples matched. Added provisional one-ended climb and midpoint side proofs to case272.md. Fresh reviews planned on mask 12 between GPU stages, before accepting new arguments. GPU 51696 mask 12 through 35M with no new squares, utilization when active 98%, 57.6 C and 203 W, memory 2751 MiB. BF_GPU=40000000 BF_FROM=30000001 BF_CHUNK=150000000 BF_WIDE=1 BF_SAVE=1 BF_SEC=3900. Next BF_CUBE=40000000 BF_MIN_S=30000001 BF_WIDE=1 BF_SAVE=1 under the original 07:48:34 UTC deadline, then BF_AUDIT_WIDE=40000000. CPU 49404 237 dominant through 48279817 products in 840s. If timed out, consider BF_PIVOT=1 and BF_SIDE=1 to avoid slow pivot loops. Next 243 at 52..53 and singletons 299/230 and 299/256 as recorded at 05:29:43. For remaining three 299 cases use 249, 251 and 258 individually.


### 2026-12-15 05:48:33 UTC · 2h 59m elapsed, 2h 0m remaining

BF_MID=299 cleared all 41 charged rows including 249,251,258 singleton heights 4<35, 4<20 and 3<18 respectively with the BF_PIVOT BF_RAY setup recorded at 05:46:20. Next BF_PEAK=299 BF_RC=382 BF_LS=s BF_HS=s BF_WINDOW=1 BF_SEC=480 for s=249,251,258 mask 3 via .\lab.cmd Run oeis-a256174, sequence in progress. GPU 51696 through s=37M. For the four-run argument added Boomerang.Wide.Hit and scaled_hit in scratch .local/bf-dec15/Cover.lean importing Proof, checked by local lake env lean --root="$base" -o "$base\Cover.olean" "$base\Cover.lean" from .local/mathlib with scratch LEAN_PATH. Exit 0 and standard axioms. Next derive coverage directly from interval, integrate into Proof.lean, rerun .\lab.cmd Verify oeis-a256174 and inspect exact outputs. Deadline 07:48:34 UTC. GPU secondary and critic follow first sweep as in prior checkpoint.


### 2026-12-15 05:52:34 UTC · 3h 4m elapsed, 1h 56m remaining

All three remaining BF_PEAK=299 singletons finished exit 0 with undecided 0. BF_RANGE_CHECKS=300 BF_FROM=286 BF_SEC=60 replayed the split and both price implementations, 137/74 original/charged. Joins and options recorded in range271.md. All-length checks now cover 1..300 except 220,272,285; the extra midpoint optimizations are discussed in case272.md. The five streaming checks at 299 used the older unmodified Peak.cs.
Lean-verified Boomerang.Wide.scaled_hit, coverage and bounded. Scratch .local/bf-dec15/CoverEnd.lean compiled. Integrated both parts in Proof.lean SHA256 FF9AAF9A436C35088C823B92675756AA954AFB283DB83E8642880DF56B06EF17, ran .\lab.cmd Verify oeis-a256174 mask 3, exit 0. Inspected #print Hit and all three exact statements, each with [propext, Classical.choice, Quot.sound], and 85 total reports (84 as above, one [propext, Quot.sound]). No warnings, errors or sorryAx. Lean reduces the balanced return to a search at any common scale, but the no-hit assumption remains external.
CPU worker 2220 BF_MID=272 BF_SIGNED=-60 BF_LS=237 BF_HS=237 BF_SINGLE=1 BF_CYCLIC_FEE=1 BF_SIDE=1 BF_PIVOT=1 BF_RAY=1 BF_DOMINANT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_SEC=2250 via .\lab.cmd Run oeis-a256174. Passed setup at 269338 pairs. GPU 51696 through s=37.9M. Next local critiques (circular sixth, dominant, context) then BF_CUBE=40000000 BF_MIN_S=30000001 BF_WIDE=1 BF_SAVE=1 BF_SEC bounded by 07:48:34 UTC.


### 2026-12-15 06:02:26 UTC · 3h 13m elapsed, 1h 46m remaining

Completed BF_GPU=40000000 BF_FROM=30000001 BF_WIDE=1 BF_CHUNK=150000000 BF_SAVE=1 mask 12, 77511310480885 selected, 17871 exact tests, 0 squares in 2548.01s. gpu-band-1-30000001-40000000.jsonl SHA256 11b367184f65d9f89835a84b5ccc4af9826616f11d167f2502cd397770d48cdb. Second BF_CUBE=40000000 BF_MIN_S=30000001 BF_WIDE=1 BF_SAVE=1 planned after isolated critics on mask 12, then BF_AUDIT_WIDE=40000000. Deadline 07:48:34 UTC. Independent midpoint 237/-60 now finished in 405.62s, 1116001895 checks, 49193520 closures, 5043510 paths, highest negative end height 7 below 60, pending 0. Together with the streaming search this leaves only 243/-18 at B=272. BF_CHECK_BOX=285 session 56195 still active under mask 3. Next attempt 243 with BF_NET=272 BF_PRIME=17 BF_SIGNED=-18 BF_LS=243 BF_HS=243 BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_WINDOW=1 BF_COMPACT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_MIN_K=52 BF_MAX_K=53 BF_EARLY13=1 BF_NEAR7=1 BF_CONTEXT=1 BF_SEC=2000 via .\lab.cmd Run oeis-a256174.


### 2026-12-15 06:12:51 UTC · 3h 24m elapsed, 1h 35m remaining

Preliminary case 285. BF_RANGE_CHECKS=285 BF_FROM=285 BF_SEC=260 exit 0, price preparations agree on 5206 cached rows and 3916 survivors. Full independent CPU multiplier audit BF_CHECK_BOX=285 BF_FROM=285 BF_SEC=5500 session 56195 running since 05:57:20. The exploratory cap distribution extends through 502. At p=19 the minimum discounted separator excess is 72 and the aggregate noncore fees total 61. BF_EC=204 BF_MID=285 and BF_PEAK=285 each finished at 1119 survivors with zero pending. Two separators cannot fit since 2*72+61=205. Added BF_TWO_SMALL=1 to Middle.cs for two small separators. Register a pair in each order when the later of the two is discovered; initially considered bounding light sum by the remaining net budget but this could overcharge discounted lights, so corrected to ordinary excess and an independent sum of the two gap rates before any run. BF_RC=205 BF_EC=276 BF_TWO_SMALL=1 BF_SIDE=1 BF_MID=285 BF_SEC=450 then same interval BF_PEAK=285 BF_SEC=450 via .\lab.cmd Run oeis-a256174 session 73156 in progress. BF_THREE=1 implemented for three separators. Require four impossible by rate and three too large for a small atom by mass. Pending tests. GPU 93646 through x=24.6M, split and square controls passed. BF_CONTEXT=1 session 72635 243 at 52..53 through 1.77 billion joins at 600s. Still 0 gains but not finished. Deadline 07:48:34 UTC.


### 2026-12-15 06:23:31 UTC · 3h 34m elapsed, 1h 25m remaining

At 285 both BF_MID and BF_PEAK cleared the 1292 charged rows at caps 205..276. The two integral product totals agree including the empty word at 6668460. BF_MID uses BF_TWO_SMALL=1 BF_SIDE=1. At caps 277..300, BF_MID=285 BF_RC=277 BF_EC=300 BF_TWO_SMALL=1 BF_SIDE=1 BF_PIVOT=1 BF_THREE=1 BF_SEC=800 exited with pending 0 of 403, largest k surplus -3 and heights 5,5. BF_PEAK second check active in session 61172. BF_CHECK_BOX=285 mask 3 still running, 1412 CPU seconds. Extended range_checks.py to optionally tabulate coverage and intersections with the sixth-count test on 285, needs invocation. Scratch Lean Bonus16.lean extends cost_bound to separate full prices and valuation costs with an additive bonus. A first compilation is being tested, no new verification claim yet. BF_CONTEXT=1 session 72635 through 3.19 billion joins and still no first negative gain at 243. BF_CUBE second pass worker 93646 through x=26.9M. No errors so far. Deadline 07:48:34 UTC.


### 2026-12-15 06:33:35 UTC · 3h 45m elapsed, 1h 14m remaining

At 285 BF_PEAK=285 BF_RC=277 BF_EC=300 completed in 436.9 s with one pending row among 403: 162/-4, k0=25. This group matched BF_MID exactly at 58470337 integral words including identity. BF_PEAK=285 BF_RC=277 BF_EC=300 BF_LS=162 BF_HS=162 BF_SIGNED=-4 BF_WINDOW=1 BF_SEC=360 excluded the exceptional row in 26.1 s. BF_RANGE_CHECKS=300 BF_FROM=230 BF_SEC=250 exit 0 with both price calculations agreeing on 7651 original and 5530 charged rows, including 5206/3916 at 285. 2814 at 285 through cap 300, 1005 outside that cap after the circular bound. BF_CHECK_BOX=285 still in progress as required before accepting the cached range. Next cap 301..315 brings the charged count to 3000. Test both methods with BF_RC=301 BF_EC=315, same options as 277..300.
Lean: first Bonus16.lean failed due to a mismatched c and d in the cancelling exponent and reported sorryAx; corrected exponent and deprecated ite_true spelling in BonusFix.lean exit 0. Simple272.lean failed on missing nil premise and an unknown divisibility lemma; corrected with explicit lambda and dvd_sub. FullPrices.lean exit 0 all scratch reports standard. Integrated a generic cost_bonus with cost_bound as corollary and all four price272 theorems with allocation272 into Proof.lean SHA256 C29B8F90E5DF8915696DC870697FDE110B114A44198A9BED87AC15A5E901A25B. Canonical .\lab.cmd Verify oeis-a256174 running session 98155. No verification designation pending final statement and report checks. BF_CONTEXT=1 on 243 in session 72635 1830s of 2000, still no positive gain. BF_CUBE=40000000 session 93646 through x=28.5M. Deadline 07:48:34 UTC.


### 2026-12-15 06:43:46 UTC · 3h 55m elapsed, 1h 4m remaining

Scratch Bridge.lean and Total272.lean compiled exit 0, standard axioms. rawTop and normalized_return transport a signed exponent magnitude from the common integer matrix to each normalized product. total272 combines all four prices directly for a rational return. Scratch K243.lean failed due to implicit exponents in IsCoprime.pow_left and pow_right. K243b.lean with typed powers passed, deriving k>=52 from the 13 exponent and the two energy digit bounds. Pending canonical integration and verification. New stronger observation for k<=53: after the first three chronological digits (a,b,c), top x3 must be divisible by 13^4 because the bottom at four is N*x3 and both coordinates at four have valuation at least 5. Similarly x2 divisible by 13². Hence 13 divides both a,b. If a+b<52 direct arithmetic gives only (13,13,117),(13,26,130),(26,13,156), all contradict a-b+c<=102. This height cap follows at every prefix from the same energy argument as the first digit. Next prove this stronger endpoint bound formally. BF_CHECK_BOX=285 still running. BF_MID=285 at 301..315 passed small pivots at 397.67s. BF_CUBE second pass through x=30000000. Deadline 07:48:34 UTC.


### 2026-12-15 06:51:41 UTC · 4h 3m elapsed, 0h 56m remaining

At B285 BF_MID=285 BF_RC=301 BF_EC=315 BF_PIVOT=1 BF_SIDE=1 BF_THREE=1 BF_TWO_SMALL=1 completed 891.68s with 224740510 nonempty I, height bounds 6,6 and pending 0 of 186. BF_PEAK=285 same cap range now running in session 47253. BF_CHECK_BOX=285 session 56195 still running. BF_CUBE=40000000 session 93646 now past x=31.2M. Scratch First.lean still running session 75645, high memory use on omega branch, plan finite replacement.
New 243 attack: extend the x2/x3 argument to every prefix j<k. Its raw top x_j must be divisible by 13^(2j+1-(k-50)), from the next bottom and adjugate. Consecutive gains at 13 force a digit modulo 169. Experimental Python via venv stdin on this row with energy, area and no 17 prices reached depths 0,7,9,10,13,14 for k=51..56, no solutions. With additional necessary 17 total ≥119, 16,3,7 prices reached 6,7,9,11,13 for 52..56, 57..58 time guarded pilots incomplete. Next implement and check independently two fast enumerators for k=51..60, both under the existing masks, using .\lab.cmd Run oeis-a256174. Need new high critic for attack and 285 after GPU. Deadline 07:48:34 UTC.


### 2026-12-15 06:59:16 UTC · 4h 10m elapsed, 0h 49m remaining

BF_CHECK_BOX=285 BF_FROM=285 BF_SEC=5500 completed exit 0, all 5206 independent rows matched in 3278.16s. BF_PEAK=285 cap 301..315 through 152499350 I. GPU BF_CUBE=40000000 mask 12 through x=32600000. Scratch First.lean stopped by me after >240 CPU seconds and fluctuating memory up to 16 GB, no verdict. Replaced large omega computation with prefix243 for all prefixes and three bounded Fin 169 tests. Prefix.lean failed due to cast, PrefixB.lean compiled. Two.lean needed explicit Prime (13:ℤ), TwoB.lean passed.
Integrated Bridge, Total272, K243b, PrefixB, TwoB into Proof.lean SHA256 CBEDEC100CC641B263ABD9134796A825486E078AE579A9785704BDF915AB854F. Canonical .\lab.cmd Verify oeis-a256174 mask 12 LEAN_NUM_THREADS=1 exit 0 (verifiedFinal.txt). Inspected rawTop and ValuationAt and exact printed statements for Boomerang.Projection.Cyclic.normalized_return, total272, length243, prefix243, first_two243. All five Lean-verified with [propext, Classical.choice, Quot.sound]. Of 96 reports only the two allocation proofs have fewer axioms. No warnings, errors or sorryAx. This verifies the prefix implication, not the searches.
BF_GAIN13=60 BF_SEC=1950 mask 3 via .\lab.cmd Run oeis-a256174 session 88440 PID 24400 still running for k=60. Preliminary k=51..59 depths 0,7,9,10,13,14,18,19,20 via primitive vectors and area bound. At 59 visited 1078444914 nodes in 230.27s. New audit13.py for raw continuants with no area or primitivity, Python direct controls up to k55, arithmetic table size 28730, 14349 seeds for k>=55. Next after GPU sweep run BF_AUDIT_WIDE=40000000 BF_SEC=90, high local critics of case285 and 243, BF_AUDIT13=60 BF_SEC=900 mask 12. If k60 CPU is too slow use cheaper refills and extra charges. Deadline 07:48:34 UTC.


### 2026-12-15 07:09:30 UTC · 4h 20m elapsed, 0h 39m remaining

Final 301..315 group at 285 matches, BF_PEAK=285 exit 0 in 694.3s with I=224740511 and undecided 0 of 186. Both calculations clear 3000 of 3916 charged rows, 916 left, 845 after moment6. BF_PREFIX285=5 pilot exit 0 on 65 rows invalidated by my observation that r=p^2 can occur for 11,13. Relaxed deficit shortcut to require just one obligatory non-gain after a unit drop. BF_PREFIX285=6 BF_LIMIT=50000000 BF_SEC=520 mask 12 via .\lab.cmd Run oeis-a256174 finished in 390.17s with 74/74 dual exclusions, 67 additional to moment6, same 61117794 total nodes in each check. This leaves 842 charged rows without word or prefix checks and 778 after moment6.
B220 s=196 n2=-59. Reverse raw divisibility q_j=max(0,4j+2-(2k-59)) plus fee minima 16/52/60/32 at 5/11/13/17. BF_EVEN220=35 BF_SEC=280 preliminary 64-bit prefix run exited with no depth k-1 reached for 31..34, pending at k=35. At 31 the first reverse digit is 4 mod 8, leaving at most one further even but both parity groups require another even. New BF_EVEN220=35 BF_SEC=1500 mask 3 session 77803 uses 128 bits, parity minima and exact last run. Through k=34, 120007901 nodes at 34. Need independent checks. BF_GAIN13=60 still running at 60, session 88440. BF_CUBE=40000000 through x=35.1M, session 93646. Next BF_AUDIT_WIDE=40000000, fresh high local reviews and BF_AUDIT13=60 on mask 12. Generalized prefix formalization in scratch Dual.lean, Opt.lean exit 0 standard axiom lists. Replaced specialized peeling lemma with general gain_prefix, added dual_gain for reverse product and retained identical prefix243 statement. .\lab.cmd Verify oeis-a256174 mask 12 LEAN_NUM_THREADS=1 session 74708 running to verifiedDual.txt. Deadline 07:48:34 UTC.


### 2026-12-15 07:17:16 UTC · 4h 28m elapsed, 0h 31m remaining

Canonical .\lab.cmd Verify oeis-a256174 exit 0 on Proof.lean SHA256 1F372BA6B100CCC823A3A9B62CF69E6D418511FB45109836CCB89556ADAF1B2E. Inspected runMat, exact gain_prefix and dual_gain statements, and unchanged prefix243 after using the generic lemma. All Lean-verified with [propext, Classical.choice, Quot.sound]. No errors, warnings or sorryAx in verifiedDual.txt, 96 of 98 reports use these three and only allocation275, allocation272 use fewer. The new statements support both signs of the prime-power prefix argument in prefix.md. No verification claim for the resulting computation.
CPU BF_GAIN13 at k=60 now approaching its original time limit. Developed optional BF_LIMBS=2 in Gain13.cs. First build failed on a shadowed variable, corrected. The first double-word implementation refilled unnecessarily while the low word was still full. Adjusted to discard the high word before a refill. BF_GAIN13=58 BF_LIMBS=2 BF_SEC=120 exit 0, all original node and depth counts match at k=51..58. At k=58 reduced refills to 10810 and time to 3.251s. Use BF_FROM=60 BF_GAIN13=60 BF_LIMBS=2 BF_SEC=1100 if needed. BF_EVEN220=35 through 2080374784 visits, first digit 28. Added audit220.py with independent primitive-pair check. BF_CUBE=40000000 through x=38.8M, no hits. Next after completion BF_AUDIT_WIDE=40000000, BF_AUDIT13=60, isolated critics, BF_AUDIT220=35 on mask 12 via .\lab.cmd Run oeis-a256174 for each computation. Checked masks, temporary sleep request active. Deadline 07:48:34 UTC.


### 2026-12-15 07:21:49 UTC · 4h 33m elapsed, 0h 26m remaining

BF_CUBE=40000000 BF_MIN_S=30000001 BF_WIDE=1 BF_SAVE=1 exit 0 4275.25s, SHA256 d523b1f272d6446029af20144fcf750c43f547e417eec7bde8b0b722622e19a3. All split and square controls passed. BF_AUDIT_WIDE=40000000 BF_SEC=90 exit 0, 77511310480885 new pairs in each enumeration (126 inner-run modular survivors), no new square hits. Combined 177168687537433 pairs in each, 2 hits outside required band. Informal four-run exclusion extends through B=40000001, see wide.md.
Independent raw BF_AUDIT13=60 initially finished 51..58 then stopped with an assertion in the overflow handler at 59. Splitting only the third digit of a single two-digit start was insufficient on a dense branch. Fixed to partition any later digit and count shared levels once. BF_AUDIT13=60 BF_SEC=900 mask 12 completed 51..60 exit 0. Lookups compared directly and complete depth totals matched exact Python controls through 55, maximum depth at 60 was 23 after 32583123162 nodes. BF_GAIN13=60 BF_SEC=1950 also completed on mask 3 exit 0, reaching 23 at 60 after 10737528872 visits in 1415.133 s on that length alone. Full counts in prefix.md. Thus the 243 row and B272 are now excluded, combining with the 37 earlier rows. This brings the computational lower bound to 298 of the first 300, with only 220 and 285 remaining.
Local isolated high gpt-oss:20b critique of the forced residues at 13 hit the 14000 token limit, no completed response. Independent self-review: the second digit after a drop can cost one only at a high and the next top is a unit precisely because the digit is below 169. The digit limit follows from both approach and exit ramps, giving at least r^3/2 total even for an internal run. The d<=1 look-ahead is only before k-2. The GPU has neither that look-ahead nor the area test and admits digits through 204. With q before a step both raw entries U,V are multiples of 13^q, including V=N^2*xprev. At q=7 mod 8 the missing high digit in the residue modulo 169 is taken from the next limb. All counted groups exhaust, no valid word can enter an empty next level.
At 220 BF_EVEN220=35 BF_SEC=1500 finished exit 0, k=35 2885237302 nodes in 672.67s, balanced last-digit completions never returned. BF_AUDIT220=35 BF_SEC=600 exited 0 in under 6s, depths 0,23,27,32,33. For 35 it imposes exact energy on the final forced digit, so depth 34 is empty there. Next apply the final congruence on the negative fold at the previous scale and allow up to 37 runs in the 160-bit kernel. Removed a redundant last-area check with an incorrect sign before any such run. High fee critic active, then BF_AUDIT220=36 and 285 critic. Deadline 07:48:34 UTC.


### 2026-12-15 07:27:07 UTC · 4h 38m elapsed, 0h 21m remaining

B220 BF_AUDIT220=36 BF_SEC=360 mask 12 exit 0, depths 0,23,27,32,33,34 in 31..36. Last case 74.397s, new final congruence tests equality on the negative ray modulo 65536 at the scale before removing the penultimate common factor. For 37 the individual equality options at primes 11,13,17 are impossible even before the 2-credit. Started BF_AUDIT220=37 BF_FROM=37 BF_SEC=1120 mask 12 via .\lab.cmd Run oeis-a256174 session 37345 PID7728. Checkpoints per first digit to .local/bf-dec15/audit37.txt. If unfinished resume BF_FIRST_DIGIT=1+last completed. Planning independent raw checker at 36 if sufficient time.
Local high isolated gpt-oss:20b reviews of the 220 fee prune and 285 two/three separator enumeration hit 14000 tokens respectively in 85.3s and 83.4s. No completed answers. Self-review: on a known prefix a complete internal high block meeting the charge triggers full credit. Otherwise the only usable part of a block completed outside can be on the initial and terminal high strings, and ceil(b*h/h0) leaves at most (h0-h)*(p-1) in the equality alternative. In Middle at 285 the registration is before the small-gap pair loop, so self-pairs are included. Price sorting happens only after the small stage, preserving its breaks by mass. Each light wrap strictly increases output mass. An all-small ordered triple can close only in the large stage, and at most one large gap is possible. Singletons at the cut cannot create an omitted closure: earlier integral closure splits the atoms. Height and I totals agree with the separate streaming enumeration.
Grouped extension at 285. BF_GROUP285=8 BF_SEC=520 via .\lab.cmd Run oeis-a256174 mask 3 and BF_RAW285=8 BF_SEC=180 mask 12 each exit 0 on all six envelopes (both orientations at 11,13,19). This covers 31 additional rows with deficit 7..8, including 29 missed by the circular bound. Max depth 22. In the generalized code at 11/13 a top unit with budget 1 can use a digit divisible by p^2. In particular residue h=0 now starts at the positive multiple p^2. At B272 the old digit limit still excludes such multiples. Replayed BF_AUDIT13=60 BF_SEC=180 mask 12, all 10 levels of maximum length identical with previous depth profiles through 60. BF_GAIN13=60 BF_LIMBS=2 BF_SEC=680 mask 3 generalized code through 59, session 34929. Deadline 07:48:34 UTC.


### 2026-12-15 07:37:35 UTC · 4h 49m elapsed, 0h 10m remaining

New formal result: scratch Even.lean on the k=31 parity obstruction at 220 compiled successfully. Integrated into Proof.lean SHA256 8FCAF2E174B79750134CD45AD5212A845FAFEAA3BEBFBAECEF0FA43C5AC57AF8. .\lab.cmd Verify oeis-a256174 with mask 12 LEAN_NUM_THREADS=1 exit 0, verified31.txt. Printed statement and axiom audit checked. Lean-verified Boomerang.Projection.Cyclic.exclude31 for length 31, even totals, positive digits, return at 48620 and negative-exponent equation with numerator coprime to 2. No warning, error or sorryAx. 99 reports including 97 with [propext, Classical.choice, Quot.sound], allocation275 with [propext, Quot.sound] and allocation272 with [propext]. This is 22 additional audited declarations in the session.
BF_AUDIT220=36 BF_RAW220=1 BF_SEC=430 mask 12 exit 0. Different raw CUDA kernel, unscaled X and N^2 Xprev in 160 bits, independent 31..36 depths 0,23,27,31,33,34, no full moment candidate. Both GPU methods use the same price table and group scheduler, 31..35 also have CPU checks. BF_AUDIT220=37 still partial through first reverse digit 19 (session 37345). With mask 12 shared by both CUDA driver processes and verification, mask 3 shared by the two C# checks, aggregate confinement stayed at four of sixteen logical processors. CPU BF_GAIN13=60 BF_LIMBS=2 BF_SEC=680 replay exited 0 on final generalized code, identical full counts to the single-word run, with 1803390 refills at k=60 in 619.129s.
BF_GROUP285=9 BF_FROM=9 BF_PRIME=13 BF_SEC=380 and BF_RAW285=9 BF_FROM=9 BF_PRIME=13 BF_SEC=200 cleared four further rows on both signs, masks 3 and 12. Next BF_GROUP285=10 BF_FROM=9 BF_PRIME=19 BF_SEC=650 and corresponding BF_RAW285=10 BF_SEC=200, sessions 56875/64387, ten further rows. Started BF_GROUP285=9 BF_FROM=9 BF_PRIME=11 BF_DIRECTION=1 BF_SEC=550 on five remaining positive rows session 38696. Need BF_RAW285=9 with those exact filters. All computations from .\lab.cmd Run oeis-a256174. Saved 126 generated files matching untracked mid/peak/net *.in in .local/bf-dec15/generated-inputs, none were tracked. Deadline 07:48:34 UTC.


### 2026-12-15 07:47:14 UTC · 4h 58m elapsed, 0h 1m remaining

At 220 the last row at s=196 now requires 38..50 runs. See case220.md. All runs below used .\lab.cmd Run oeis-a256174 on the RTX 5080 or CPU, masks 3 and 12 combined. BF_AUDIT220=34 BF_RAW220=1 BF_CHECK11=1 BF_SEC=50 control exit 0 with depths 0,12,15,18. For k=37 set BF_FROM=37 BF_AUDIT220=37 on mask 12. Ascending primitive run BF_SEC=1120 completed first digits 1..28 (depth 35) before timing out on 29 at step 0. Descending raw run BF_RAW220=1 BF_CHECK11=1 BF_FIRST_DIGIT=22 BF_DESCEND=1 BF_SEC=428 completed 76..24 before timing out on 23 at step 0, depth 29 through 29 and 32 through 24. Each whole job exited 1 at its own time guard. PowerShell compared the completed digit lists in .local/bf-dec15/audit37.txt and raw37high.txt to 1..28 and 29..76, respectively, restricting the latter to >=29. Exact coverage, overlap 24..28. This is a union of completed disjoint subranges, not a double pass for 37. Also tested the new single-first-digit splitter with raw and CHECK11, first=last=28, second 41..196 and 33..40, BF_SEC=145 and 80 on mask 3. Both exited 0, depths 17 and 24. No conclusion from any interrupted branch.
At 285 both jobs for 19 through 10 completed (depth 17). BF_FROM=9 BF_PRIME=11 BF_DIRECTION=1 with BF_GROUP285=9 BF_SEC=550 on mask 3 or BF_RAW285=9 BF_SEC=220 on mask 12 both exit 0. Five additional rows cleared. CPU 10069162309 visits, GPU 16774980922 prefixes from pairs, both depth 25. BF_RANGE_CHECKS=300 BF_FROM=230 BF_SEC=160 exit 0 gave 735 before these five. With positive 11 included by default, BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=100 mask 3 exited 0, reproducing 7651 inputs, 5530 after prices overall and partitioning the 3916 survivors at 285 into 3000 word, 124 prefix, 62 further circular and 730 remaining. Confirmed 730 printed rows in finalPart.txt. For the two remaining at slack 9, a new BF_FROM=9 BF_PRIME=11 BF_DIRECTION=-1 BF_RAW285=9 BF_SEC=72 on mask 3 exited 0 with depth 23 and 7896978981 prefixes from pairs. Keep both rows in 730 until the CPU cross-check. Next use BF_GROUP285=9 BF_FROM=9 BF_PRIME=11 BF_DIRECTION=-1 BF_SEC=750 mask 3 in a fresh shell, see case285.md. No active search workers. Original deadline 07:48:34 UTC.


### 2026-12-15 07:48:03 UTC · 4h 59m elapsed, 0h 0m remaining

Closing review of the five-hour session (02:48:34 to 07:48:34 UTC). The general lower bound remains open. No counterexample. Informal finite computations settle 70 more B, namely 230..284 and 286..300, including the 546-move minimum at 272. This leaves 220 and 285 among 1..300. The two four-run enumerations reach B=40000001. See problem.md, range271.md, case272.md, wide.md and the two partial-case notes. Finite searches are outside Lean. Verified the Proof.lean SHA256 unchanged since the final successful compilation, axiom report counts 77 before this session and 99 now, with 97 standard triples and two subsets. The high-effort local model reviews that exhausted generation limits gave no verdict. The separate adversarial checks were self-review. No submission or novelty claim.
Closing tooling check initially stopped on a Git line-ending warning under PowerShell Stop. With normal warning handling the local file targets in 10 changed research notes resolved and all 19 changed Python files parsed. No research workers left. Next check the two negative 11 rows by the CPU command above. For 220 rederive the precision and fee conditions before extending either GPU checker past 37. The current scheduler deliberately rejects 38.
## Next CPU cross-check after the five-hour session

Use a fresh project-root PowerShell shell. This checks the two negative-exponent rows at 11 described in [the remaining cases at 285](case285.md#pending-independent-check).

    (Get-Process -Id $PID).ProcessorAffinity = 3
    $env:BF_GROUP285 = '9'
    $env:BF_FROM = '9'
    $env:BF_PRIME = '11'
    $env:BF_DIRECTION = '-1'
    $env:BF_SEC = '750'
    .\lab.cmd Run oeis-a256174

Check that both rows are covered, that the envelope is (11, -1, 9, 234, 96, 3123276), and that the job completes without reaching the length threshold. The raw run reached depth 23. The two implementations count different sets of intermediate states. If corroborated, update the partition in range_checks.py and rerun its comparison before reducing 730 to 728.

### 2026-12-15 08:15:49 UTC · 2 min elapsed, 478 min to 16:13:15 UTC

New eight-hour session on oeis-a256174, start 2026-12-15T08:13:15Z, duration 28800 seconds, deadline 2026-12-15T16:13:15Z. Same target and negation as problem.md, a positive B with a returning word in fewer than 2(B+1) moves. No other campaign workers observed. Awake active PID 5500. Read README, skill, guide and campaign notes. .\lab.cmd List, .\setup.cmd Check and Local exit 0 (WinGet missing, no installation). RTX 5080, 16 logical CPUs. Reserve affinity masks 3 and 12, one thread per heavy task. Ollama list has gpt-oss:20b and .\lab.cmd Benchmark correct 16 stop. Test passed dependencies and Z3 then hit Lake.olean error 5 as did Verify demo in sandbox. Windows account retry started. These are tooling checks.
OEIS https://oeis.org/A256174/internal and https://lefttosolve.com/p/oeis-a256174 via web, accessed today. The exact conjecture still appears open there, H1 balanced proved and H2 open. No solution found in ID and title search. Direct web opens of OEIS, agent brief, wiki failures and frontier unavailable. Keep previous local snapshots as data. Resumed the pending BF_GROUP285=9 BF_FROM=9 BF_PRIME=11 BF_DIRECTION=-1 BF_SEC=750 via .\lab.cmd Run oeis-a256174 mask 3, session 46662. Two rows and the expected envelope matched. Next assess stronger exclusions at 220 and four-run discriminants.


### 2026-12-15 08:21:30 UTC · 8 min elapsed, 472 min to 16:13:15 UTC

Windows-account .\lab.cmd Verify demo passed, consecutive_even uses propext, Classical.choice and Quot.sound only. BF_GROUP285=9 (negative 11) exit 0 in 185.822s for 4667156040 visits, 15319559 refills, maximum depth 23 as in the previous raw check. Both rules predate this run. Updated range_checks.py and ran BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=120 via .\lab.cmd Run oeis-a256174 mask 3. Exit 0, 7651 inputs and 5530 after prices. Of 3916 at 285, 3000 word, 126 prefix, 62 further circular, 728 remaining (.local/bf-eight/partition.txt, line count checked). Updated case285.md and problem.md. New BF_GROUP285=10 BF_FROM=10 BF_PRIME=13 BF_SEC=2500 mask 3 session 4129 envelope (13,-1,10,255,55,2592456), 5 including 4 passing moment6. Need independent BF_RAW285=10 with same filters.
GPU RTX 5080, mask 12 BF_GPU=60000000 BF_FROM=40000001 BF_WIDE=1 BF_SAVE=1 BF_CHUNK=150000000 BF_SEC=11000, session 67627 via .\lab.cmd Run oeis-a256174. 1300 wide and 2400 narrow CPU comparisons passed with GPU faster, large controls passed. Through 40.9M at last check in .local/bf-eight/band60.txt. Python 11024 mask 12, PowerShell 3424 mask 3. Next BF_CUBE=60000000 BF_MIN_S=40000001 BF_WIDE=1 BF_SAVE=1 after reviewing bounds. Jobs confined to four of 16 logical processors. No shared hard percentage quota.
Exploration at 220. Cyclic merging at 13 gives exactly one pending light at termination when n=-1, but the light may itself contain several runs and a linear cut need not leave an integral complement after deleting one digit. No conclusion yet. Moment6 values T/12 approximately 1.1125e9 and 7.5068e8 for 14 and 16 are inside previous bounds. Turn next to the three exceptional cases at 61. Factored R=4q+sign via SymPy as a lead. At +7 R=385 times 32651873621. Direct three_fast.test with cofactor=4 and node guard 200000 reached the guard on the interior 1111 for +7,-8,-11 and on both interiors at 19,-5. Endpoints closed. Aim to reserve mass at the other prime with a meet in the middle, then accelerate the two-tail test. No exclusion from these probes.


### 2026-12-15 08:27:01 UTC · 13 min elapsed, 467 min to 16:13:15 UTC

At +7 the previous reserve.py and weight61.py used both endpoint rays together and reached charge 31 with a time limit of 120s on the final tails. New rent61.py uses a middle digit between two projective rays, one fixed at (1,0), and verifies primality by trial division. BF_RENT61=1 BF_W=35 BF_SEC=80 via .\lab.cmd Run oeis-a256174 gave exact least projected weight 35 for 32651873621, positive witness in output, 30 small controls. BF_RENT61=2 BF_W=35 BF_SEC=2100 session 6119 running on mask 3 for the full two-tail test. No input conclusion yet.
B285. A UTF8 read of the partition transcript failed, re-read as UTF16. Nine rows with k1-|n2|=1 merit parity checks. Audit_cost.price probe via venv Python: old price 24 at 13 yet internal mass minimum 65. New fees285.py and optional BF_FEES_EXT=1 in Peak.cs, Middle.cs. For 2s-k0>315, .\lab.cmd Run oeis-a256174 BF_FEES285=1 BF_SEC=120 mask 3 exit 0. Nonvanishing for weights less than 3,5,4 at 11,13,19 respectively. Under k-|n| less than those numbers, both prefix implementations exhausted all six envelopes (448 row-prime occurrences over 916 rows). Depths 10,10,14,15,5,8. New common noncore cost 97, with 19 still 72. Plan BF_PEAK=285 BF_RC=316 BF_EC=350 BF_FEES_EXT=1 BF_SEC=3600 and BF_MID=285 with same options plus BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1. Test 335 first if needed. No verified extension until these finish. Pending g13.txt and rent61.txt on mask 3. Mask 12 RTX 5080 through 42M, 199W 56.6C at observation. Adjusted cube.py bound to 60M and audit_wide.py to include 40M interval. 2*60M^2+3*60M<2^53, device checks both floor inequalities. Deadline 16:13:15 UTC.


### 2026-12-15 08:36 UTC · Paused at user request after approximately 23 minutes

Stopped the 08:13:15 UTC session early. Original deadline 2026-12-15T16:13:15Z, approximately 7 h 37 min unused. No automatic restart. StopAwake and AwakeStatus both inactive. Stop-Process returned a null-reference error, so I reconfirmed the exact campaign PIDs and stopped them individually with Process.Kill and WaitForExit. All three confirmed exited. No remaining Python, Gain13 or Lean workers. Sessions 4129, 6119 and 67627 exited 1 by cancellation, not a mathematical result.

Completed B285 correction to 728 outstanding rows, with case285.md, problem.md and range_checks.py updated. Uniform prices control passed as above, BF_FEES_EXT changes to both C# programs untested. At B220 the same gap remains. No new full proof. The +7 reserve price 35 was checked but the full tail search and grouped 13 search did not finish. Neither has resumable internal checkpoints. See preceding entries for parameters.

GPU partial data in gpu-band-1-40000001-60000000.jsonl. Checked 37 contiguous completed blocks through 43700000, 34292112050651 selected, 7885 modular survivors, zero square hits, first pass only. The independent four-run result remains through B=40000001. In a fresh project-root PowerShell after explicitly resuming, run

    (Get-Process -Id $PID).ProcessorAffinity=12
    $env:BF_GPU='60000000'
    $env:BF_FROM='43700001'
    $env:BF_CHUNK='150000000'
    $env:BF_WIDE='1'
    $env:BF_SAVE='1'
    $env:BF_SEC='10000'
    .\lab.cmd Run oeis-a256174

Adjust the time guard to the remaining budget. Preserve the partial file and combine only complete, contiguous blocks with the new output before the saved-file audit. BF_CUBE=60000000 BF_MIN_S=40000001 remains entirely pending.

Lean draft at end of Proof.lean. For N=2T with T odd and nonempty balanced return, a multiple of 2 is required. The number of even digits has the same parity as the length since the sum is even. Thus an even run cap K gives length minus even count at most K-2. The absolute exponent z at 2 is at most that difference by the normalized scale. Nine of the 728 outstanding rows have z=K-1, identified by a UTF16 read of .local/bf-eight/partition.txt. Kept all nine in the reported total pending review. Initial .\lab.cmd Verify oeis-a256174 failed at the cast before pow_add in even_cap, with a deprecation warning and sorryAx in the failed build. See .local/bf-eight/evenCap.txt. Edited the cast and deprecated name, but the retry was interrupted and no evenCap2.txt was produced. Neither new theorem is claimed Lean-verified. Next in a fresh shell set affinity 3 and LEAN_NUM_THREADS=1, run .\lab.cmd Verify oeis-a256174 and inspect the statements, diagnostics and axioms. High-effort criticism of new arguments still pending. No submission.

### 2026-12-15 08:46:40 UTC · New eight-hour run

User requested eight hours continuing Boomerang Fractions after the earlier pause. Start 2026-12-15T08:46:40Z, duration 28800 s, deadline 2026-12-15T16:46:40Z. Awake active PID 3748. No previous search workers found. Target and negation unchanged, see problem.md. List, setup Check and Local, ollama list and setup Test succeeded, demo axioms standard, benchmark 16 correct. RTX 5080 and 16 logical processors. Restrict heavy launchers to masks 3 and 12, one thread for Lean and BLAS. No combined job quota. Continue the pending even_cap check, the partial GPU range from 43700001 and the two missing B. Scratch output under .local/bf-0846. Do not count cancelled work.

### 2026-12-15 08:54:05 UTC · 7 min elapsed, 473 min to 16:46:40 UTC

Public status rechecked 2026-12-15 at https://lefttosolve.com/p/oeis-a256174 and the indexed https://oeis.org/A256174. The former still shows R1 H1 proved, H2 open. No solution found by ID and title. Direct web access to OEIS internal and Wiki frontier unavailable. No novelty claim.
.\lab.cmd Verify demo then .\lab.cmd Verify oeis-a256174 exited 0. v4.36.0 mathlib toolchain, Proof.lean SHA256 956F8ADD2642567FB3D12409F59C2C4366ADED94ADBE91130FDB3A0DF5F41EF3. Checked definitions and both printed statements, no diagnostics or sorryAx, valuation_scale and even_cap both [propext, Classical.choice, Quot.sound], .local/bf-0846/even.txt. Lean-verified. Fresh .\lab.cmd Ask high gpt-oss:20b requested first flaw in parity proof, No completed response, no review verdict. Independent self-review checked determinant sign and actual even K and both orientations. Applied to .local/bf-eight/partition.txt by venv Python and independently via updated range_checks.py BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 .\lab.cmd Run oeis-a256174 on mask 3. Exit 0, 7651 inputs, 5530 after charges. 285 has 3916 = 3000 word + 126 prefix + 62 further circular + 9 even cap + 719 remaining, line count checked in .local/bf-0846/part.txt. See case285.md. No general solution.
GPU mask 12 session 90839 restarted from 43700001 with BF_GPU=60000000 BF_FROM=43700001 BF_WIDE=1 BF_CHUNK=150000000 BF_SAVE=1 BF_SEC=10000. CPU controls 1300 wide and 2400 narrow slower than GPU and agree, large controls passed. Through 44.3M at last check, band.txt. Mask 3 session 92565 BF_PEAK=285 BF_RC=316 BF_EC=335 BF_FEES_EXT=1 BF_SEC=2700 via .\lab.cmd Run oeis-a256174 active peak335.txt with rho 74. Next independent BF_MID=285 with same bounds and BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1. AwakeStatus active. Nonexistent net.py was a path error, correct driver window_check.py. At 220 cyclic reduction at 13 alone has the same pending light obstruction as before. Try a stronger use of mandatory contiguous blocks at 11 and 17 together with the 13-grammar.

### 2026-12-15 09:07:37 UTC · 20 min elapsed, 460 min to 16:46:40 UTC

B285 BF_MID=285 RC=316 EC=335 FEES_EXT=1 TWO_SMALL=1 THREE=1 SIDE=1 PIVOT=1 (prefix BF_ for each) SEC=3000 via .\lab.cmd Run oeis-a256174 exited 0. Matched streaming, 123765074 nonempty I, gains 5,6, maximum surplus -34, pending 0/249. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 exit 0, 524 remaining printed and counted in .local/bf-0846/part335.txt, overlaps 34 prefix+17 circle+3 even out of 249. Updated case285.md, problem.md, range_checks.py. Informal computational result outside Lean. New BF_FEES_EXT=1 BF_EXTRA285=1 BF_RC=336 BF_EC=345 BF_SEC=4400 on mask 3 for BF_PEAK=285 (session 33474) and separately BF_MID=285 with BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1 (31956). First mid345 failed compilation from shadowing n, fixed to exponent, new run mid345b.txt. Both passed small stage with 998427 I including empty. Neither finished yet. All sessions still on 16:46:40 UTC deadline. GPU session 90839 through 46.7M on mask 12. AwakeStatus active. New scratch Single.lean in .local/bf-0846 aims at a general two-unit bound by projection modulo p instead of relying on the gain proof.

### 2026-12-15 09:21:18 UTC · 34 min elapsed, 446 min to 16:46:40 UTC

B285 independent 336..345 midpoint with BF_EXTRA285 and BF_FEES_EXT via .\lab.cmd Run oeis-a256174 exit 0, 62302798 nonempty I, heights 5,5, surplus -46, pending 0/109. Updated range_checks.py. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 exited 0, 89 additional exclusions, 435 remaining (part345.txt). case285.md and problem.md updated.
BF_MID=285 BF_RC=346 BF_EC=365 BF_EXTRA285=1 BF_FEES_EXT=1 BF_SIDE=1 BF_PIVOT=1 BF_THREE=1 BF_TWO_SMALL=1 BF_SEC=5600 hit three-separator limits because s=234 can fit three separations. Implemented the small triples (first occurrence of latest registered gap, call Close with large=false). Following run mid365b hit 1500000 path guard as did BF_HS=230 and the 346..355 subgroup. New BF_PACK285=1 packs all short nongains with identical parent, integral tail and ray at infinity, storing only sorted pairs of last digit and rate with the common prefix data. Unpack reproduces the same unreduced x,y before each large join. Full group pack365 still reached guard. BF_HS=230 BF_PACK285=1 with settings above got through in session 31458, 150 rows, 564910 nongains compressed into 42383 groups, 1199391 stored, pack365lo.txt. 37 high subtotals separately needed (231..234). BF_NET285=1 session 89676 for the full 187 at 365 still working, >262M I so far. No new completed group. GPU mask 12 session 90839 reached 49.1M at last check. AwakeStatus active. No cl, g++ or clang in shell.
At 220 new BF_RAY220=1 on top of net38 setup above. .\lab.cmd Run oeis-a256174 exit 0 in 4s for preparation only. 98449 I, 59855 A, 719039 P, 7730 R and 194617 G (ray38.txt). Uses distance to open high end at 5,11,17 and no equality allowance at 11 and 17 for k>=38. No completed search. Need proof review and controls. Next account for credit overlap across pairs before attempting a full run.

### 2026-12-15 09:31:38 UTC · 44 min elapsed, 436 min to 16:46:40 UTC

Diagnostics for 220 at s=196 with BF_NET=220 BF_PRIME=13 BF_LS=196 BF_HS=196 BF_WINDOW=1 BF_PREP=1 BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_COMPACT=1 BF_DYADIC= BF_MIN_K=38 BF_SEC=180 BF_RAY220=1 BF_SAMPLE220=1 via .\lab.cmd Run oeis-a256174 (sample38.txt, exit 0). Window.cs seed 220+Kind, 300000 pairs/class. Populations A×I 5892664895, P×R 5558171470, G×compatible I 1493512306. Test + large outputs 19815 / 26134 / 17157 including 566 / 6361 / 6880 allowing more resonances. Estimate only. No cl, g++ or clang on PATH. Need prune extensions. Algebra probe for four runs, X=x+b²/(N+b), Y=y−a²/(N−a), r=X/x, t=Y/y, h=rt. Sympy identity (1+h)(h−1)²−(rh−1)(th−1)=−h(r−1)(t−1), no obstruction yet.
285 first pass BF_NET=285 BF_NET285=1 BF_COMPACT=1 BF_RC=346 BF_EC=365 BF_SEC=5300 passed 187/187, 365095255 I including empty, 998759458 joins, 898.7 s (n365.txt). Independent BF_MID=285 RC=346 EC=365 FEES_EXT=TWO_SMALL=THREE=SIDE=PIVOT=EXTRA285=PACK285=1 SEC=5600 with BF_ prefix hit storage guard twice on LS=231 HS=234 and HS=233 (pack365hi/a, 1471791 and 1365733 before heads). This is a method limit. HS=230 and LS=231 HS=232 still running (pack365lo/b, sessions 31458/49352, affinity 3). Six unresolved higher s rows identified by parsing part345.txt, keep 435 until independent check. GPU session 90839 through 50900000, affinity 12. Awake active. Next check the four-run boundary y=2b by factoring a difference of squares and formalize if sound.

### 2026-12-15 09:41:31 UTC · 54 min elapsed, 426 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 exit 0 (outerverify.txt, SHA256 of Proof.lean 34D98DFB0A1B1FF25C9543C9181CDDA175780DC4D847E1FADEF0C1D6AFDF5FFA). Rechecked Four definition, #print Four.thin and Four.outer_growth, exact hypotheses and conclusions as above. Both Lean-verified with propext, Classical.choice and Quot.sound only. No warning, error, sorryAx or new axiom in report. Did not prove the conjecture. Next: set C=UV²/N², a positive integer from outer_dvd. Parity and Jacobi probes for C=1 inconclusive. New proof candidate C>1: for C=1 write N=k ab, k²=xy and E ab=kd+1, whence a,b,k pairwise coprime and a²|P,b²|Q. Then a⁴|D_a=P²−G and b⁴|D_b=F−Q². But D_a=b²N/(xL), D_b=a²NL/y with L=F/(NP)>1. Exclude a≥b from D_a<a⁴ and b>a from D_b<b⁴ using L<1+1/a. Verify identities, generalize, then formalize. Midpoint searches remain active at 1290 and 840 s, GPU 52.5M.

### 2026-12-15 09:43:13 UTC · 56 min elapsed, 424 min to 16:46:40 UTC

For C=1 avoid the rational multiplier. With a=s−y, b=s−x, h=x−a=y−b, A=(x−2a)N−ah and D=(y−2b)N+bh, expansion gives UAD−V²N²=h²(EN²−U(dN+V)). Hence C AD=V⁴, so C divides V⁴. In the unit case k²=U, N=abk, Eab=kd+1. Then b y D ≡ (bk)² ≡ 1 mod a, and −a x A ≡ (ak)² ≡ 1 mod b. Thus a⁴|A, b⁴|D. If a>b, A < (b²+(a−b)/2)ab < a⁴. If b>a, E<0 so D<a³b+bh<b⁴. C=2 forces 2U square contradicting thin. Plan formalize C≥3 and strengthen Four.cubic via sharp bound on UV². Building scratch Outer.olean on mask 3, same clock and CPU limits. Awake active.

### 2026-12-15 09:48:11 UTC · 61 min elapsed, 419 min to 16:46:40 UTC

Index.lean index1 failed on explicit exponent in IsCoprime.pow_left. index2 corrected that, failed in abs_lt due to swapped inequality premises. index3 corrected the order. Scratch exit 0, standard axioms for outer_index, triple_square_bound and cubic28. Linter noted unused hu in cubic_shape, remove before integration. Revised power-large.md to derive h≥max(a,b) from endpoint bounds plus band. Next full .\lab.cmd Verify oeis-a256174 after integration. Subsequent idea: if C squarefree then N=kV and U=Ck². For p|C dividing a, p cannot divide b too, and p divides D only to order 1 if it divides D at all, since C−byD is then 0 mod p². This restricts A/a⁴ to a short list of rational values for each C. Test exact congruence obstructions for small C. Awake active, mask 3 + 12 as before.

### 2026-12-15 09:51:35 UTC · 64 min elapsed, 416 min to 16:46:40 UTC

BF_OUTER_INDEX=15 .\lab.cmd Run oeis-a256174 (quot15.txt) exited 0. Moduli 2,3,4,5,7,8,9,11,13,16,17,19 with control N=10 at odd moduli. Squarefree C=3,5,7 each retain two splits, even requiring a pronic residue. Congruences alone inconclusive. Stronger general candidate: C+d y D=a²(E+d(N+s)), C+d x A=b²(E+d(N−s)). Thus a²|CA, since (CA)²=CA²(C+d y D)−d y A(ab)⁴, and similarly b²|CD. Multiplying the identities by CA and CD respectively shows a⁴|C²A, b⁴|C²D. Consequently positive u=C²A/a⁴ and v=C²D/b⁴ satisfy uv=C³ for EVERY C, without any squarefree hypothesis. Verify by polynomial expansion and Lean. This suggests enumerating divisors of C³, solving v/u≈(a/b)^6 x/y to bound endpoint ratio, then enclosing E=(d√(CU)+C)/V between consecutive integers using exact intervals for s>40000000. For fixed C the width should be O(1/s²). Full Verify in progress, GPU 54.1M first pass only.

### 2026-12-15 09:56:12 UTC · 69 min elapsed, 411 min to 16:46:40 UTC

Important correction. The identity for (CA)² alone gives a² | (CA)². To get a² | CA, use the monic equation z²=T A z−k b⁴ with z=CA/a², T=E+d(N+s), k=d y. A rational root of a monic integer quadratic is integral. This is the integer_root helper in Index.lean split1. New proposed power improvement: write r=max(a,b)/min(a,b), h₀=√(a²+b²), w=r+1/r, K=max(u,v)/min(u,v), J=K+1/K, q=E²/C. Replacing h with h₀ and L by 1 gives limiting values K₀=r⁶(r+√(1+r²))/(1+√(1+r²)), q₀=(w−2)(w+1+√(w(w+2))). SymPy exact resultant of q²−2q(w−2)(w+1)+(w−2)² and q w⁴+2w³−(3q+2)w²−4w+q+2−J in w gives F(q,J), weighted degree 10 with q weight 1, J weight 3. Its discriminant in J is 128 q²(q+4)(2q+1)²(q²−q+1)²(q²+q−3)². Need show F(q,J)≠0 using 2q nonsquare, then C⁻¹⁰ ≤ |F| ≪ C¹¹/s² would force N ≪ s^(3−1/21). This is a proof candidate only. Next save symbolic verifier and check error bounds independently. GPU through 54.8M and both packed workers progressing.

### 2026-12-15 10:01:09 UTC · 74 min elapsed, 406 min to 16:46:40 UTC

BF_OUTER_RESULTANT=1 .\lab.cmd Run oeis-a256174 exit 0 with affinity 3 (outerres.txt). Verified the cleared sign identities, discriminants, rational square identities, resultant weighted degree 10 and coefficient norm 1612. Integer comparison 27^21·2^100<28^42 passed. Wrote [outer-index.md](outer-index.md) with the proof candidate (3N)^21<s^62. This would give the first exponent improvement in this campaign's four-run upper bound. Final analytic steps still require a separate review. New integrated SHA256 B3DAC800F5C9D22919AE4A4609C3B2249A83568EF819001A6D008A605289D43C is building (cubeVerify.txt). Check status, printed statements, all errors and axioms. GPU first pass 55500000, pack365lo/b 2490/2010 s. Next design finite divisor search for all small C at s>40000000 and an independent reversed test.

### 2026-12-15 10:09:13 UTC · 82 min elapsed, 398 min to 16:46:40 UTC

Updated outer_gap.py and inverse_gap.py with the sharper interval. BF_OUTER_GAP=100000 via .\lab.cmd Run oeis-a256174 exit 0 (gap100b.txt, mask 12). 8248761 divisor pairs, 15824 preliminary candidates. Of 31648 sign assignments, 164 hit the square obstruction, 30054 were ruled out using r⁶<4K, and the remaining 1430 failed direct modular tests, largest modulus used 29. None left. Next independent BF_INV_GAP=100000 with the same S=40000000, different inversion and modulus loops. Running CPU under masks 3 and 12, 4/16 cores combined. GPU recently 98%, 57°C and 201W. Awake active.

### 2026-12-15 10:12:06 UTC · 85 min elapsed, 395 min to 16:46:40 UTC

Independent BF_INV_GAP=100000 exit 0, inv100.txt affinity 12, 112.8s, same 8248761 pairs, 1152 signed tests, 94 excluded by 2C and 1058 by moduli no larger than 29. [index-gap.md](index-gap.md) records both checks and proposed 5100N<s³. New short proof of separation via R=(B₁−A₁J)²−32q(2q+1)²(J²−4). BF_OUTER_RESULTANT=1 run again, pell.txt exit 0. Verified equality of the norm and the resultant and zero remainder after substituting the comparison values. Since J²−4=(K−1/K)² and 2q is not square, R cannot vanish. Replaced the longer discriminant argument in [outer-index.md](outer-index.md). Scratch Index.olean built successfully under mask 12, next formalize C^10 R as a nonzero integer for any actual return, aiming to include the comparison identity. Review outside Lean queued between GPU runs.

### 2026-12-15 10:20:54 UTC · 94 min elapsed, 386 min to 16:46:40 UTC

Formal development after Boxes. boxes2 compiled the polynomial error conversion but had one pretty-printer failure. boxes3 isolated that proof, then failed on recursion depth for s^126. boxes4 compiled the exponent conversion with maxRecDepth 8000 but printing that last proof needs the same setting. Scale.lean: scale1 passed bounds for ratios and dimensions, scale2 had an abs_of_nonneg mismatch, scale3 corrected the rewrite but omitted hc in linarith only, scale4 exit 0 added the multiplier and J bounds. Scratch files and UTF-16 reports under .local/bf-0846. Next compose the real estimates, transfer the integer hypotheses and run full Verify. pack365c session 97969 got through storage at 1629042 objects for 12 rows, ~880 MB. pack365b nearing completion, GPU 58400000 and working.

### 2026-12-15 10:27:36 UTC · 100 min elapsed, 380 min to 16:46:40 UTC

Formal connection. factor2 failed on redundant ring after field_simp. factor3 exit 0. power1 could not resolve private nonsquare across modules, power2 included it and revealed one redundant rfl, an abs rewrite and depth issue, power3 then needed reassociation before exact_mod_cast. power4 exit 0 with the printed Four N s x y → (3*N)^21<s^62 and only propext, Classical.choice, Quot.sound. Will append combined Bound.lean and run .\lab.cmd Verify oeis-a256174 for the actual campaign, preserving previous statements. Verification is still pending. Rent61.py restarted session 50463, P=32651873621 charge 35 controls passed. GPU through at least 59300000. Local review planned after GPU band completes.

### 2026-12-15 10:30:59 UTC · 104 min elapsed, 376 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 exited 0 with affinity 12, Lean/Mathlib v4.36.0, powerverify.txt and Proof.lean SHA256 08C562D4D0753A5F9342493E58D74432160127CDAEC3B3AFC4F7835FCBFCEDC9. Rechecked #print Boomerang.Four.power_bound : ∀ {N s x y : ℤ}, Four N s x y → (3*N)^21 < s^62. Same exact Four as above. Axioms propext, Classical.choice and Quot.sound only. No warnings, errors, failed pretty printing, sorryAx or new axioms. Lean-verified for four runs. Updated [proof notes](outer-index.md) and problem.md. This leaves the actual minimum open. Rechecked [parent](https://lefttosolve.com/p/oeis-a256174) and [four-run step](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H1), both open in the retrieved pages with the same parent goal and restrictions. OEIS direct fetch failed, upstream lean-toolchain inaccessible through web and HTTP 429 from PowerShell. No claim of novelty or upstream compatibility, no submission. GPU close to finishing the subtotal sweep.

### 2026-12-15 10:35:49 UTC · 109 min elapsed, 371 min to 16:46:40 UTC

GPU subtotal pass completed through 60,000,000. Final 163 blocks BF_GPU=60000000 BF_FROM=43700001 BF_CHUNK=150000000 BF_WIDE=1 BF_SAVE=1 BF_SEC=10000 via .\lab.cmd Run oeis-a256174 exit 0, 6155.13s, 187168786820193 tested, 43162 modular survivors, no squares. SHA256 730b702c95d5cac80c6cffc88aee668ffa187c3427cf406245fdc5a4fc9119f4, earlier 37 blocks SHA256 0bd887983f2862b1348ae6b24099e770e51581ec9c18fdf4e7fb3c32e0032d1d. No upgrade until independent x,y sweep BF_CUBE=60000000 BF_MIN_S=40000001 BF_WIDE=1 BF_SAVE=1 BF_SEC=16500 on mask 12 and BF_AUDIT_WIDE=60000000 pass. Windows refused the separate temporary Ollama server command by policy. No changes to server. Used existing loopback server with num_thread=1 and 100% GPU placement instead, CPU affinity not inherited on existing server. Observed llama-server near one core plus mask 3 for two simultaneous CPU tasks (combined ~19%). AwakeStatus active.

### 2026-12-15 10:40:08 UTC · 113 min elapsed, 367 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 exit 0 prverify.txt, Proof.lean SHA256 532EC4A7DFAA4D24A02F45C597149DEEC9AC301D24CA2BDCB51386D6C95336DA. Read both exact #prints and axiom lines, no warnings, errors, failed pretty or sorryAx. Lean-verified Four.common_exponent for g>0 dividing N,s,x,y and Four at N>s² gives (3N)^21 g^41<s^62. Projection.four_cofactor_exponent for p prime q=p^e, m>0, B or B+1=mq and nonempty balanced positive lists of length ≤4, common subtotal <B, value 1 at B(B+1), gives (3q)^21<2^123 m^143. Only propext, Classical.choice, Quot.sound. Retain older estimates for smaller m.
BF_SIGNED_INDEX=1 via .\lab.cmd Run oeis-a256174 on mask 12 sign1 and sign2 both exit 0. New identity H(C,E,Y)H(C,E,−Y)=C^10 R(E²/C,2+Y²/C³), Y=v−u. H has weights 2,1,3 and degree 10, coefficient sum 72. Nonzero by separation. Predicted stronger bound 6N^11 < s^31 via scaling (9N²C,3NE,27N³Y) to compare with height t=√(a²+b²), removing L and V/N perturbations. H vanishes on comparison triple by exact polynomial remainder. Use Box estimates H=s, δ=4s/N. Try formalizing this more direct argument. 285 and 61 jobs still running. GPU independent sweep active past x=30.2M.

### 2026-12-15 10:49:44 UTC · 123 min elapsed, 357 min to 16:46:40 UTC

Lean-verified stronger four-run bound 9N^11<s^31. Full .\lab.cmd Verify oeis-a256174 exited 0 sigverify.txt under affinity 12, Lean and Mathlib v4.36.0, SHA256 045D84283020966D3E8CE22ED07155939040874927436B104D9ABB5067C5572C. Audited #print Boomerang.Four.signed_bound : ∀ {N s x y : ℤ}, Four N s x y → 9 * N ^ 11 < s ^ 31. Four is the cleared equation at 0<x,y<s, s²<N. Axioms propext, Classical.choice and Quot.sound only, same for signed_comparison and signed_separation. No warnings, errors or sorryAx. No claim to resolve larger remaining subtotals or longer words. Added signed-index.md, updated problem.md. Next profile the cost of a second-prime reserve with 61, then prove the improved cofactor estimate.

### 2026-12-15 10:58:38 UTC · 131 min elapsed, 349 min to 16:46:40 UTC

61 status. BF_PROBE61=35 BF_EXTRA61=1 BF_SEC=100 diagnostic via .\lab.cmd Run oeis-a256174 incomplete after 11173888 nodes, 1188840 charge cuts and width 247232. BF_RENT61=2 BF_W=35 BF_SEC=2100 transposing run rent61.txt hit guard too, no exclusion. Reopen with a way to control high-denominator transitions, e.g. fix both neighboring digits before branching on a denominator with unconstrained top digits. Preserve +7 as unresolved.
Changed approach to orders at the point [a:b:h:N]=[0:0:0:1] on the homogeneous quartic EN²−U(dN+V)=0. With N=1 expand h²=((a²+b²)+V(d+V)+(a+b)(d+V)h)/(1−d−V) in power series. Exact columns, rank over p=524287. BF_JETS=20 BF_SHOW=1 mask 12 via .\lab.cmd Run oeis-a256174 exit 0 (jets20.txt, 3.193s) after packed Gaussian controls. Dimension 1 at degree 20, order 31 and zero at 32. Unexpected dimension 5 for degree 6 order 9 vs E³,EC,u,v, so try exact basis recovery. Degree 11 order 17 has dimension 3. BF_JETS=32 mask 12 session 33193 extending the scan. Awake active.

### 2026-12-15 11:04:34 UTC · 137 min elapsed, 343 min to 16:46:40 UTC

Integrated projected theorem. sc1 scratch and full .\lab.cmd Verify oeis-a256174 exit 0 scalecheck.txt with mask 12, Lean and Mathlib 4.36.0, Proof.lean SHA256 374B236A19522568BCC9A9A2DB6EF51726002ACB1144579D0AE87C06805539D7. Rechecked exact #print Four.common_signed on Four N s x y with 0<g dividing N,s,x,y, conclusion 9 N^11 g^20 < s^31, and Projection.four_signed_cofactor for nonempty positive balanced list length ≤4, subtotal below B, value 1, B or B+1=mq, m>0 and q=p^e, p prime. Conclusion 9q^11 < 2^60 m^69. Standard axioms only, no warnings, errors, failed prints or sorryAx. Reused earlier prime-power argument in private four_scales, prior statements still compiled.
285 final group BF_MID=285 BF_RC=346 BF_EC=365 BF_FEES_EXT=1 BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1 BF_EXTRA285=1 BF_PACK285=1 BF_SEC=5600 BF_LS=233 BF_HS=234 mask 3 pack365c.txt via .\lab.cmd Run oeis-a256174 exited 0. 2817.09s, 2118228837 tests, 365099360 products, height 6/7, largest surplus −64, pending 0/12. All 187 covered with earlier two batches and independent net split. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 via launcher mask 3 exit 0 part365.txt (4.16s) exact partition accounted 145 new rows, 290 remaining. Intermediate product counts need not match because the free energy bound in Middle.cs does not include the return to starting height required in Window.cs. Rechecked small-gap ordering, pack decoding, heights, envelopes, charges and guards. Awake active. GPU x=35.1M row completed.

### 2026-12-15 11:09:17 UTC · 142 min elapsed, 338 min to 16:46:40 UTC

Confirmed the 285 overlap in part365.txt (145 new + 42 earlier) and documented pack, triples, separate envelopes and reproductions in case285.md and problem.md. Added BF_FUSE285=1 to Middle.cs for packed 285 groups. Cache light matrices and their standalone net costs. Test top and bottom residues modulo p² before concatenating full integer matrices. A candidate must fit with its final digit's net cost, by superadditivity. Lifted only the optional packed storage guards to 4.5M word/path records, 6.5M endings and 15M pairs, with >50 GB free. Controls .\lab.cmd Run oeis-a256174 BF_MID=285 BF_RC=336 BF_EC=345 BF_LS=220 BF_HS=220 BF_SIGNED=31 BF_FEES_EXT=1 BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1 BF_EXTRA285=1 BF_PACK285=1 BF_SEC=120 in both modes. fusetest0 and fusetest1 exited 0, 7895 products, 3764 closures, 237 paths, bounds 2/2, maximum surplus −102. Launch independent full 366–385 check with these modes, no LS/HS/signed, BF_FUSE285=1 BF_SEC=17700 pack385.txt. Net session 59222 past 360M joins, GPU session 98312 past x35.8M, awake active.

### 2026-12-15 11:15:24 UTC · 148 min elapsed, 332 min to 16:46:40 UTC

BF_PROFILE220=6 BF_SEC=120 via .\lab.cmd Run oeis-a256174 affinity 12 prof6 and prof6b exit 0. Numerical six-harmonic feasibility probe for a relaxation, M=392, E=899972, Q=E/3−δ²/M, y(0)=−δ/M, ∫F=Nδ and T at the D6 upper target. Seed 761+δ, sine/cosine projection and first derivative penalty. At δ=14 and 16 the T errors are <7e−13 relative, with dense-mesh maximum slopes plus margin <0.971 and <0.958. For δ=18 the attempted fit exceeds slope 2 as expected, independently excluded by endpoint5. The smooth fit only tests a relaxation (no exact run slopes, D5 integrality or return), so supplies neither a candidate return nor a mathematical exclusion. Do not keep optimizing that relaxation by itself. Return to the discrete constraints. GPU x through 36500000, 285 scans are still progressing.

### 2026-12-15 11:21:40 UTC · 155 min elapsed, 325 min to 16:46:40 UTC

BF_MATRIX_FEE=1 via .\lab.cmd Run oeis-a256174 mask 12 exit 0 fee220.txt. In matrixfee.py checked 1296,20736,104976 pairs of rank-one classes, 120,1320,4896 invertible classes vs high digits for p=5,11,17 respectively, 5000 random splits each with seed 220197 and single digit costs. BF_NET=220 BF_PRIME=13 BF_LS=196 BF_HS=196 BF_WINDOW=1 BF_PREP=1 BF_CYCLIC_FEE=1 BF_TIGHT=1 BF_RUN_ARC=1 BF_WIDTH=1 BF_COMPACT=1 BF_MIN_K=38 BF_SEC=240 BF_RAY220=1 BF_MATRIX220=1 BF_SAMPLE220=1 mask 12 mat220.txt pilot completed, exact vs lifted 1500 words per prime seed 220194. However tables grew to 62933 A,755327 P,104438 I,8078 R,205532 G vs 59855/719039/98449/7730/194617. Even allowing for slightly better rejection in some tests the setup is worse. The higher price allowed for partial v2 and the ηD term cancel the hoped-for saving. No complete search with this mode. Try strengthening anchored G using signed gains and exact rays. GPU through 37.3M, 285 both live, Awake active.

### 2026-12-15 11:30:05 UTC · 163 min elapsed, 317 min to 16:46:40 UTC

BF_TILT_TEST=8 BF_SEC=120 via .\lab.cmd Run oeis-a256174 mask 12 tilt8.txt exit 0. Exact arc.py count controls on 17,576 balanced words and 2,199,618 subintervals for the two time coordinates t±z. Tilted block has length m+az, scaled area A+a z², energy E+a z³ and centered first moment L+a(2E+3z(mz−A))+z³ for a=±1. Apply Cauchy in both coordinates and keep the same sign of total L. For selected color a the variance of time is bounded below by packing missing steps as close as possible to the block, concave in the number placed at the left, so only two extremes are needed. BF_TILT220=1 plus preceding BF_BRANCH220=200000 mask 12 exit 0 tilt38.txt. Only nine fewer P words (hence different P sample), A subtree calls barely changed 18.81→18.70 million, G 616305→616302. Weak at this row. No need to pursue this alone. Next consider signed 2-adic input required by a large 13-integral substring and possible outside words under a tight net budget. 285 scans past 1.56B net joins and 873M middle tests. GPU through 38.2M. Awake active.

### 2026-12-15 11:40:20 UTC · 173 min elapsed, 307 min to 16:46:40 UTC

B=285 length check. Added RawLength.cs (raw top recurrence, per-level base p^6 limbs generated on demand and congruence progressions, odd deficits only). BF_LENGTH285=502 BF_SPLIT_K=28 BF_GROUP285=7 BF_SEC=450 BF_RAW_LENGTH=1 via .\lab.cmd Run oeis-a256174 mask 12 raw502.txt exit 0 in 55.05s. Tested 100 random words per group through 48 with exact BigInteger, seeds 81510+sign*p. Raw depths 15,14,20,20,23,19,24 for groups 19+,19−,13+,13−,11+,11+ short,11−. Counts 28194942,14828252,76687415,216866263,759577781,2465477,543064375. Fresh primitive passes for the shared BF_SPLIT_K=28 flag, without BF_RAW_LENGTH, with BF_PRIME=19 and 13 respectively (s19.txt, s13.txt exit 0). With lsplit this gives clean exits for all seven. Self-review because GPU occupied. Verified q_j=max(0,2j+1−loss) even, each first residue update uses previous scaled top for q_j−2, initial sign, unconstrained prefix and reserve by parity. The groups originate from candidates(335), include C through 502, and condition on k≤|n|+7. No whole 285 row claimed by these length-only tests. Current 385 jobs and GPU remain live.

### 2026-12-15 11:41:26 UTC · 174 min elapsed, 306 min to 16:46:40 UTC

New goal for four runs, test 2^15 N < s³ at N>s². Already know C>100000, s>40000000. Under the opposite inequality C≤3952544 by the 140/99 bound. Also h>M, V=Mm<r s²/(2r+1)², sqrt(U)<3s/4 from 2U=s²+E<s²+s/2. Hence (r+1) sqrt(C) < 3·32768/16=6144. Since g(h)<2 and L²<9/8, K=v/u<9r^6/4 so u>2 C³/(3(6144−sqrt(C))³). Use that latter restriction with sqrt(C) rounded down, and the second error row with r sqrt(C)<6144 uniformly. All displayed bounds only use inequalities on r and r sqrt(C) and hold for R=6144/sqrt(C) even when R^6<4K. Seek two checks, using direct ratio and inverse integer interval independently. Primary BF_STRONG=32768 BF_SEC=5400 BF_SAVE=1 via .\lab.cmd Run oeis-a256174 affinity 12. If there are surviving signed pairs, retain them for stronger modular tests.

### 2026-12-15 11:45:11 UTC · 178 min elapsed, 302 min to 16:46:40 UTC

BF_JET_REL=9 BF_SEC=90 via .\lab.cmd Run oeis-a256174 mask 12 in brief shared time with strong_gap.py and GPU. jetrel.txt exit 0. For the extra degree 6/order 9 integral form W obtained by antisymmetrizing basis element 0 under (a,b,N)↦(b,a,−N), samples of rational pairs in the quotient by the monic h² relation indicate the first dependence at weight 6. It predicts the new square (W+u+v)² = C(2C²+CE²+E⁴−E(v−u)). Exact symbolic check still required. Goal is a short rational root identity, then a Lean proof, and investigate its implications for divisibility. Four-run strong gap through 500000, GPU x=39700000, 285 scans active.

### 2026-12-15 11:59:23 UTC · 192 min elapsed, 288 min to 16:46:40 UTC

Square consequence under investigation. For p∥C one gets p|E iff p divides both u,v. If p∤E, the new square gives E³≡v−u mod p. In particular if C is squarefree and gcd(u,v)=1, put u=A³,v=D³, AD=C. Then E³≡(D−A)³ mod C. Aim to prove 0<|E|−|D−A|<C, implying some prime divisor of C is 1 mod 3. If C itself is a large prime the remaining u,v case is p,p², requiring p|E, ruled out by |E|³<2 max(u,v). Preliminary derivation uses L and h estimates from outer-index.md. Review both signs carefully. Full verification session 71673 still live, memory steady near 10 GB. Strong-gap through 2.6M. Wrote inverse_strong.py for the second pass, not launched yet. Awake active.

### 2026-12-15 12:00:40 UTC · 194 min elapsed, 286 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 on mask 12 (sqverify1.txt) exited 0, peak private ~11.2 GB. Proof.lean SHA256 051031F22B52F3D57DBF97569A869306D0A772991821546E39F283C1E942B6A4. Checked #print Boomerang.Four.outer_square and Four definition in the source. For every Four N s x y and every C,u,v satisfying the three displayed equations of outer_index, IsSquare (C*(2*C²+C E²+E⁴−E(v−u))), E=2xy−s². Standard propext, Classical.choice, Quot.sound only, no warnings, errors, failed prints or sorryAx. This part is Lean-verified. Self-review of informal consequences while GPU occupied. A shorter inequality emerged. Put i=a(h−b), j=b(h−a). Then V³(E³+3CE−(v−u))=C(EV(i²+j²)−Cij), by (EV−C)²=CUd². Its sign is that of E since EV>C for d>0. For the upper |E|³<2 max(u,v), use x y²(d+V/N)³/(a⁶L) for d>0 or y x²(−d−V/N)³ L/b⁶ for d<0. Need check and formalize. Current strong through 2800000, GPU x=40800000, both 385 jobs live.

### 2026-12-15 12:12:12 UTC · 205 min elapsed, 275 min to 16:46:40 UTC

priii2 exits 0 for prime_interval. priv1 checked prime_bridge, prv1 combined cube and modular cases, mask 12 narrow imports scratch Lean, both exit 0. Inserted into Proof.lean with outer_cubes and prime_index, SHA256 7F000D36722BC91EF3BB2A7821E3EC6D77F87A02726CD7C96EDC42EB9639FCB9. Full .\lab.cmd Verify oeis-a256174 session 84140 output primefull1.txt/err launched with inherited mask 12 and guard 18 GB or 950s. Prime result awaiting exact full file and axiom audit. Independent C inverse through 500000. GPU x=41700000, 285 net ~3.94B joins, independent ~3.04B tests, awake active.

### 2026-12-15 12:17:33 UTC · 210 min elapsed, 270 min to 16:46:40 UTC

The first full .\lab.cmd Verify oeis-a256174 primefull1 exited 1 at 11.12 GB peak from a pre-existing declaration square_divisor. Its cascading errors and sorryAx disqualify prime_index. Renamed private helper to prime_square_complement and started primefull2, same mask, guard and launcher, session 61120. Proof.lean SHA256 2D59C4E45FFBE6BBD669402A104D39106A42FFC36A951CA1A65FF51BB6B09A43. index-prime.md has full derivation. Critic unavailable during long GPU search. Adversarial self-review checked signs D−W, inequality including m=1, congruence direction for p∥C, and A=1,B=2 edge of squarefree extension. The squarefree coprime extension is informal. The degree 8 jet dimension six is already accounted for by E⁴, E²C, C², Eu, Ev, EZ. Earlier count without EZ need not suggest a new generator. Search of notes (corrected rg file glob on Windows, queue.md absent) gave no other prime-power quotient argument. For higher powers p^n the inference p^n|Z need not follow from the square alone. Pursue an extra residue restriction when p∥C and E<0.

### 2026-12-15 12:22:58 UTC · 216 min elapsed, 264 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 (primefull2, session 61120) on mask 12 exit 0 with ~11.23GB peak private. Read back Four and #print outer_cubes, prime_index, both #print axioms reports give only propext, Classical.choice, Quot.sound. No warnings, errors, failed printing or placeholders. SHA256 unchanged 2D59C4E45FFBE6BBD669402A104D39106A42FFC36A951CA1A65FF51BB6B09A43. **Lean-verified** for every Four N s x y, p : ℕ prime, xy((s−x)(s−y))²=N²p implies p%3=1. Updated index-prime.md and problem.md. No novelty claim.

Separate finite diagnostics. BF_MOD_INDEX=32 then 64 BF_SEC=180 via .\lab.cmd Run oeis-a256174 (mask 12, modidx.txt and modidx64.txt, exits 0). For u=1 all tested local unit C classes allowed some E, even after imposing the square identity. If C odd then a,b,h odd N even and E≡7 mod 8. Parity follows already from C=E(V−dN)+Ud² mod 2 and EN²=U(dN+V). Correction to mod_index.py comment, swapping a,b and negating N changes (u,v) to (−v,−u), not (v,u). Its results apply only to u=1. Now checking v=1 directly (BF_REVERSE_INDEX=1 BF_MOD_INDEX=64 BF_SEC=180, rev64.txt). Lean proof uses the signed change correctly. For squarefree C, U=Ck² and N=abk via P²=CU, and C|ab. For a prime p with M=pc, m=b, h=pH, N=pcb k, ε=sign(x−y), e=|E|, the new candidate identity is H(e cb+ε)=b³−c³. Check and use this to constrain the smaller endpoint. Awake active.

### 2026-12-15 12:27:36 UTC · 220 min elapsed, 260 min to 16:46:40 UTC

Scratch Lean guard mask 12 first neg2 failed due to two redundant dsimp calls. Corrected neg3 exit 0, then combined with stronger prime_interval, prime_bridge and prime_cases in gpr, exit 0. Hash-guarded replacement of the previous section in Proof.lean, keeping original public statement and adding prime_index_ordered with p%24=1 on x<y. New SHA256 D01E7CDF1554317C95B1FEED21953EEB0148B4F344109C2215C936EBF0EBAC3E. Full .\lab.cmd Verify oeis-a256174 mask 12 18GB/950s guard in orderfull1 session 45159. Awake active. CPU n385 4.8B, pack385 3.78B, inverse through 1.5M, GPU x=42.6M.

New endpoint restriction in prime branch. Write M=pc, m the smaller, h=p(c+g). Then k=N/(M m) is integral by P²=Up. We have g(mk−ε)=c(c²+ε), k²=(2c+g)(m+p(c+g)), and (h−m)N+ε mh=p m⁴. Since p∤m and gcd(c,m)=1, the last identity divided by p shows gcd(c,g)=1. Thus g|c²+ε and 2c+g | (g²−4ε)² using 2c+g|k². Need check constants, sign, cancellation and whether g²=4ε. Goal an explicit upper bound on p in terms of s.

### 2026-12-15 12:32:37 UTC · 225 min elapsed, 255 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 orderfull1 exit 0, max private 11177635840 under guard. Verified exact #print Boomerang.Four.prime_index_ordered, prime_index and Four definition. For all Four N s x y with prime p and xy((s−x)(s−y))²=N²p, p%3=1 ∧ (x<y → p%24=1). Both #print axioms reports only propext, Classical.choice, Quot.sound, no warnings, errors or sorryAx. Lean-verified at Proof.lean D01E7CDF1554317C95B1FEED21953EEB0148B4F344109C2215C936EBF0EBAC3E. Updated index-prime.md and problem.md. No outside submission.

prime_gap.py via .\lab.cmd Run oeis-a256174 mask 12 BF_PRIME_GAP=1 (pgap1) then 128 (pgap128) both exit 0. Eliminated W=m³ using S=mk=(c³+ε(c+g))/g and W²+(2cS−ε(c+g))W=cS³/(2c+g). For ε=1,g=2 the local tests still have survivors, e.g. at 128 and 81, and local obstruction alone inconclusive. New congruence lifted at t=c+1. BF_PRIME_GAP=1 BF_SPECIAL=1000 BF_SEC=120 pgspecial exit 0. Exact polynomial division verified the three residuals mod t³, leading to t³|16(p³+1−4t+19t²). For even 2≤t≤1000 only the control t=2,W=1 had square discriminant, and no pair p≥2,3p<t satisfied the divisibility. Informal size proof under review. Need justify m,p,t bounds and general T/2 | ((g/2)²−ε)² to deduce s³>450p⁷. GPU x=42.8M, independent inverse through 1.8M, net ~5.1B and pack 4.07B. Awake active.

### 2026-12-15 12:36:03 UTC · 229 min elapsed, 251 min to 16:46:40 UTC

Wrote prime-gap.md with size argument. Adversarial self-review during occupied GPU. Checked both signs after ordering M,m, cancellation in gS=c³+εH, equality in m³, coprimality of c and g, 8|g when ε=−1, the nonzero factor in (2), and exceptional p³ congruence via integer residuals including the 16, without division by a nonunit modulo t³. Constants allow s³>648p⁷ by c>(11/7)pg and g³>(11/7)(4096/289)p, then s³<(16/3)pN from p>100000, so s¹⁸<192N⁷. Informal with finite checks. New plan after search of earlier notes. In prime case take positive z=|Z|/p, q=(e²−e+1)/p. They satisfy z²=2p+e²+e(e+1)q−ep². Expand in w=(2p)^(-1/2) along the comparison curve K0=p³. At pole order ≤7 we have 16 monomials in p,e,q after reducing e² and 9 more times z. Only 24 rational constraints for a zero up to constant terms over Q(cuberoot 2). Since s≫p^(7/3), the bound on |e−e0| should make the cancellation polynomial <1 for large p. First test the rank, coefficients and first nonzero term. If successful seek an exact second obstruction. Awake active.

### 2026-12-15 12:40:51 UTC · 234 min elapsed, 246 min to 16:46:40 UTC

Prime large branch, mask 12 via .\lab.cmd Run oeis-a256174. BF_PUISEUX=7 puiseux1 exit 0 showed unique cancellation up to pole 7, all terms even except odd constant, but coefficients of order 10^9 too large. BF_CONTACT=11 BF_FROM=7 con1 exit 0 explored integer forms killing derivatives, then BF_CONTACT=10 BF_FROM=8 BF_EXTRA=0 BF_ORDER=1 BF_SAVE=1 con2 exit 0 saved prime-forms-{8,9,10}-0-{2,3,4}.json. Contact dimensions 4,5,10. BF_PICK=100000 pick1 then BF_MULT=20000 pick2 exit 0. First version printed combinations scaled by 20, corrected display to divide by multiplier. Best compact pole 10 combination [-2,0,1,1,0,-1,1,-1,-2] ignoring unit constant basis. Limit ≈1631.39511 norm 16998 and derivative leading −19.46434 after scaling. Build a stand-alone polynomial checker and analyze errors. Use w=1/√(2p), u=w²e, Q=w²q, z=|Z|/p, V=w³z. For p>100000, expect |u−u_poly|<5p^(−11/3) and a resulting value strictly between integers for the integral polynomial, which would exclude every prime C. This remains a candidate. CPU bounded by masks, awake active.

### 2026-12-15 12:45:59 UTC · 239 min elapsed, 241 min to 16:46:40 UTC

BF_PICK=100000 BF_EXPORT=1 pcert exit 0, certificate prime-contact.json SHA256 4FB6AA26E6A82372AFE26249AF5363DF76EBD5499C0C025F04A430DCE8BC23AC. BF_VERIFY_CONTACT=1 contactproof exit 0, independent standard library polynomial checker verifies full expansions without truncation. BF_SMALL_PRIME=100000 smprime exit 0 two enumerations 2507 candidates, no squares. Tightened checks and reran BF_VERIFY_PRIME=1 BF_SEC=120 via .\lab.cmd Run oeis-a256174 mask 12 verifyprime1 exit 0. All three checks pass at once, residuals ≤1000 w^19, value error ≤0.046695 w^10, derivative numerator ≤23.626842 w⁴. Wrote prime-exclusion.md and updated problem.md. **Informal proof with exact computations** for every Four, the quotient xy(ab)²/N² must be composite. Separate adversarial self-review while GPU occupied. Rechecked negative orientation, cancellation inverses, the normalization of R,X,q,z, residual bounds, derivative constants, first and second derivative propagation and final error ≤0.137375 <0.15, exact independent small cases. No GPU search needed for this result. No novelty claim. Only the preliminary congruences, cubic bounds and square identity are Lean-verified. Next try squarefree C with min(u,v)=1 by replacing q with (e³+1)/C, guarding even C separately. Awake active. Inverse through 3.4M, GPU x=44M, n385 5.85B, pack385 4.81B.

### 2026-12-15 12:50:34 UTC · 243 min elapsed, 237 min to 16:46:40 UTC

Independent large quotient pass BF_INV_STRONG=32768 BF_SAVE=1 BF_SEC=7200 via .\lab.cmd Run oeis-a256174 mask 12 session 89150 exit 0 after 2653.09s. Compared all 39 checkpoint boundaries, pair counts, skip counts and zero pending lists with primary. 211284886 pairs, 1182 skips, 2888 signed rejects vs 5650. SHA256 inverse 940EC57648678B84EB16C27088642E2FDFE16EB424921A97C477CB410DE83C31 and primary 087223E3D5C949E85F0E8E9E09033E35D159B666E566B8F9C865FD0F9FDB7539. Reviewed ratio and sign bounds including strict lower u limit and new real R. Updated index-gap.md and problem.md to 32768N<s³ informal computational proof. GPU x=44.4M and independent 285 ~5.1B tests.

Squarefree C endpoint 1 extension via BF_CONTACT3=16 and 18 BF_SAVE=1 BF_SEC=300 mask 3 ct316 and ct318 exit 0. New integer q'=(e³+1)/C of weight 4. Split into 3 graded blocks. 7 and 14 nonconstant forms at [d,d−6,d−12]. BF_CONTACT3=18 BF_LEVELS=18,11,4 BF_SAVE=1 BF_SEC=300 ct318r exit 0 gives 23. BF_PICK3=18 BF_SAVE=1 BF_SEC=240 pick318 exit 0, first choice asymptote 152622.5975 norm 3046552. Need independent expansion and bounds. First try threshold 20M, check small squarefree by two approaches.

### 2026-12-15 12:53:24 UTC · 246 min elapsed, 234 min to 16:46:40 UTC

BF_PICK3=18 BF_EXPORT=1 via .\lab.cmd Run oeis-a256174 mask 12 export3 exit 0, unit-contact.json 122 terms and degree 26 curves SHA256 0BB6454C319FADDA72AEB6450FB7BB63979A9309EE998F43C68952F3D3A3FE94. BF_VERIFY_UNIT=1 BF_SEC=180 mask 3 vu1 exit 0. Full checker bounds 0.002613 w^18 at 152622.6, 0.008192 w^11 for first derivative numerator and 0.160041 w⁴ second. BF_UNIT_SMALL=20000000 BF_UNIT_METHOD=ratio BF_SEC=1200 on mask 12 session 29595 active. Independent coarse mask 3 first u20coarse exit 1 due to overoptimistic no-square assertion. It found three square pairs at C≤100000. Added checks of original equations in both orientations via inverse_gap.possible with control. BF_UNIT_METHOD=coarse otherwise same u20coarse2 exit 0, 27.059s. Pairs (624,±719) excluded mod 11,9 respectively, (8949,±9119) mod 13,4, (34415,±41079) mod 3,4. No candidates through C=20000000 above C=100000 using |e−2^(1/3)C+sqrt(2C)/3|<2. Need finish documentation, independent ratio and adversarial self-check of squarefree unit proof.

### 2026-12-15 12:59:45 UTC · 253 min elapsed, 227 min to 16:46:40 UTC

BF_UNIT_SMALL=20000000 BF_UNIT_METHOD=ratio BF_SEC=1200 primary session 29595 exit 0 at 455.803s. Independent ratio enclosures gave no surviving squares. Reviewed signs, possible even C and odd g, nonzero exception using p>100000 as real cutoff with C in place of p, the three 122-term polynomial derivative bounds and final error 0.128764<0.14. Critic unavailable while GPU occupied, separate self-review. Written unit-exclusion.md and updated problem.md. Informal proof with exact computations that squarefree C forces both u,v>1. BF_CONTACT3=18 BF_LEVELS=19,14,7 (ctgra) and 19,13,6 (ctgrb) BF_SAVE=1 mask 3 both exit 0. Graded forms of order w with small derivative pursued to bound C by a power of a cofactor. For any d|C with C/d squarefree and coprime to d and the smaller divisor l, l|d³. Scale by l^(1/6) to smaller divisor 1, n=C/l^(2/3). New planned bound n≤K d^36. Active GPU x=45.3M, 285 independent 5.88B tests. Awake active.

### 2026-12-15 13:04:28 UTC · 257 min elapsed, 223 min to 16:46:40 UTC

Graded polynomial proof. BF_GRADED=1 via .\lab.cmd Run oeis-a256174 mask 3 graded1 exit 0. Leading term −(133384313/4)∛2 w^19. Added tighter bounds including grading of monomials and cube denominators. graded2 sent all flags but BF_VERIFY_PRIME dispatch returns first, checked 50-term certificate only. Repeated separately with BF_GRADED=1 graded3 mask 3 and BF_VERIFY_UNIT=1 vu2 mask 12 exit 0. SHA256 table 8c13cf39b7b5c84a609bd4e261841aefd1ece666b5d86b854597facf2232cfe3. Wrote quotient-factors.md. Informal proof with exact computations for any C=dR, R squarefree coprime to d and the smaller positive divisor l of the return, C≤10^16 d^22. Every prime p|C satisfies p<10^16(C/p)^21. No finite index cutoff needed. Critic still unavailable during GPU use. Separate self-review covered scaling by l^(1/6), denominator of the rational exceptional congruence including the prime 2, gcd(a,t), sign and cube of the polynomial value, and final size estimates (<18,43,1 for the three nonconstant Taylor errors). Public note linked from problem.md. Awake active. 285 pack385 ~6.28B and GPU x=45.9M.

### 2026-12-15 13:10:41 UTC · 264 min elapsed, 216 min to 16:46:40 UTC

Raised the PowerBand.cs and power_gpu.py parameter guards to m ≤ 2000, cutoff ≤ 40,000,000. Control powcontrol via lab Run BF_POWER_BAND=100 BF_CUT=20000 BF_SEC=60 exit 0, reproduced 1,717,540 pairs. CPU pow2k BF_POWER_BAND=2000 BF_MFROM=1501 BF_CUT=40000000 BF_SEC=2400 started ~13:05:20 mask 3, through 1750 in 309.5 s. Pending independent GPU replay after cube60. Cube60 processed through x=46.6M and pack385 through 6.697B tests. Awake active, workers on masks 3,3,12. No new completed cutoff yet.

### 2026-12-15 13:15:50 UTC · 269 min elapsed, 211 min to 16:46:40 UTC

B=285 pack385 exit 0. BF_MID=285 BF_RC=366 BF_EC=385 BF_FEES_EXT=1 BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1 BF_EXTRA285=1 BF_PACK285=1 BF_FUSE285=1 BF_SEC=17700. Total 7493.58s, 6,881,456,358 tests, 2,133,991,704 words, 1,207,643,900 closures, 170,880,892 paths, 2,539,626 kept. End gains ≤7,8 and k surplus −48, 0 pending of 132. Independent streaming n385 had 0/132 undecided. Partition via lab Run BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 part385 exit 0, 101 new exclusions, 31 overlaps, leaving 189 of 3916 rows in range_checks.py. Updated case285.md and problem.md. The next broad range crosses 389, allowing four separators. Consider strengthening cyclic fees first or use a smaller subgroup.

### 2026-12-15 13:17:53 UTC · 271 min elapsed, 209 min to 16:46:40 UTC

PowerBand pow2k exit 0. m=1501..2000, cutoff 40M, 738.15s, 5,158,456,012 pairs (1,334,193,768 with J=1), 4,570,980,048 discriminants, no modular survivors, max D 26,973,008,999. GPU cross-check pending. Next m=2001..2500 via lab Run BF_POWER_BAND=2500 BF_MFROM=2001 BF_CUT=40000000 BF_SEC=4800 mask 3, pow25.txt. New check_conic.py BF_CHECK_CONIC=1 BF_SEC=90 mask 12 ck7 exit 0. Independently verified 17-term polynomial P and norm, including conic vanishing after clearing denominators. Sum at majorants 5281020711/105413504000 < .051. Aim 4 N^10 g² ℓ^(2/3) < J² s^28, J denominator of Q, g=gcd(C/J,E). In particular N^5 < s^14/2 for squarefree C.

### 2026-12-15 13:29:15 UTC · 282 min elapsed, 198 min to 16:46:40 UTC

Lean scratch progress under .local/bf-0846, narrow imports. CError c7err1 exit 0 after removing redundant ring. CBounds c7b, CTerm c7t, CPrep c7prep all exit 0. CEnd c7end failed at recursion limit (power 84), c7end1 with local maxRecDepth=8000 and two coordinate identities passed. CReal c7real exit 0 combining these hypotheses. CSq c7sq probe unknown unqualified pow_dvd_pow_iff_dvd, namespaced UniqueFactorizationMonoid variant exists. c7sq1 failed on reversing the endpoints with N↦−N and u,v↦v,u, corrected to −v,−u. c7sq2 exit 0. This proves C squarefree ⇒ C | E³−Y under the endpoint and square identities. Next derive general integer separation for C=JD with D | E³−Y and g | D,E. CPU pow25 through 2250, GPU cube60 through x=48.9M, masks 3 and 12, Awake active. Deadline 16:46:40 UTC unchanged.

### 2026-12-15 13:33:04 UTC · 286 min elapsed, 194 min to 16:46:40 UTC

CInteger c7int failed on another redundant ring after field_simp, c7int1 exit 0. CJoined c7joined failed because scratch imported a private theorem, c7joined1 exit 0 after including local declarations. This checks the general end-to-end arithmetic and real implication, with signed separation among the hypotheses. Windows scratch write Append7.lean failed due to command-line length (206). No partial file. Applied direct patch to Proof.lean SHA256 EBB688F2EC7EC08F878EDFEB1A7C3C531490E2E176A692A6900BB67993343DA7, exposing the existing explicit jet_equality and retaining outer_square. Added conic_bound and squarefree_bound. Start guarded .\lab.cmd Verify oeis-a256174, mask 12, LEAN_NUM_THREADS=1, 950s 18GB guard, c7full. Check printed statements/axioms and any diagnostics. No new Lean-verified label pending that step.

### 2026-12-15 13:36:49 UTC · 290 min elapsed, 190 min to 16:46:40 UTC

Lean-verified new result. Guarded .\lab.cmd Verify oeis-a256174 on mask 12, Lean and mathlib v4.36.0 c7full exit 0, peak private 11,194,970,112 bytes, no warnings, errors, sorryAx or printing failures, stderr empty. Receipt Proof.lean SHA256 EBB688F2EC7EC08F878EDFEB1A7C3C531490E2E176A692A6900BB67993343DA7. Inspected Four and both full #print headers and #print axioms. Boomerang.Four.squarefree_bound for integers N s x y C with Four N s x y and xy((s−x)(s−y))²=N² C and Squarefree C gives 2 N^5 < s^14. Boomerang.Four.conic_bound for positive C,u,v with same quotient and both ordered endpoint equations, uv=C³, C=JD, J>0, g|D,E, D|E³−(v−u) or Squarefree C, 0<ℓ≤min(u,v) gives 64 N^30 g^6 ℓ² < J^6 s^84. Each uses only propext, Classical.choice, Quot.sound, as does outer_square after exposing the explicit root. No model review for the new theorem while GPU busy. The separate manual pass and kernel check both succeeded. Main conjecture remains open.

### 2026-12-15 13:41:16 UTC · 294 min elapsed, 186 min to 16:46:40 UTC

B=285 extra transfers. BF_ENVELOPE285=1 BF_SEC=120 via lab Run env1, env2, env3 exit 0. For the four disjoint separators, the only pure 19-high strings at ordinary excess ≤100 are (19,57) and its reverse, ordinary price 74 each. If all four are cheap only two units can be credited in total, giving 4·74+101−2=395. If one costs >100 it contains a pure block of mass ≥114 and discounted cost ≥108 (for unit sum ≥6 and digits ≤95, otherwise individually ≥108 for digit ≥114 under the current fees). For the five unresolved rows with effective C after raising the length floor ≤385 and |n19|>8, the Window 366–385 envelope dominates for every 0≤g≤9, j−g≤63. Longer words impossible by first violation using 7j ≤ ordinary cost for each atom in the accepted profile up to cost 385, with at most 3 resonant gaps and at most 4 exposed nongain lights per component. Need audit and document. Next optimize the streaming search by using small residue matrices and exact raw reconstruction on precision loss and caching the fee table. Benchmark on an existing interval and reject on any count mismatch. pow25 through 2450.

### 2026-12-15 13:45:12 UTC · 298 min elapsed, 182 min to 16:46:40 UTC

CPU pow25 exit 0, m=2001..2500 cutoff 40M. 11,759,483,280 pairs, J=1 count 2,487,627,397, 8,614,966,180 discriminants, 0 modular survivors, max D 52,271,672,419 in 1624.56s on mask 3. Next pow3 BF_MFROM=2501 BF_POWER_BAND=3000 BF_CUT=40000000 BF_SEC=6800 via lab Run mask 3. GPU cross-check for these three ranges pending cube60. B=285 transfer and joint prices via BF_ENVELOPE285=1 BF_SEC=120 env4 disproved the ancillary lower bound of 108 per long block inferred by summing 18 per unit to 6, as 95 earns 8 on 5 leaving only 86. Updated to 17 per unit up to 6, hence ≥102 for long blocks, still sufficient. env5 rejected typo extra 299 in the atom minima. Corrected to match n385 and env6 passed, as did BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 parttransfer. 7 transfer cases, 5 new, 184 remaining. BF_FAST285=1 BF_TRACE285=1 BF_NET=285 BF_NET285=1 BF_COMPACT=1 BF_RC=336 BF_EC=336 BF_SEC=420 ftest1 exit 0. Six inputs, 73,421,951 joins, 5,446,812 refills and 2698 direct exact checks in 62s. Full BigInteger replay fbase ongoing.

### 2026-12-15 13:49:02 UTC · 302 min elapsed, 178 min to 16:46:40 UTC

Window.cs pilots. fbase exit 0, 72.0s. Lazy refill ftest2 exit 0 but took 86.8s with 9,226,190 refills so removed lazy mode. Added a second digit of radix 19^7, checked updates and sampled direct raw products and full price scans. ftest3 exit 0, 32.7s, 741901 refills, 2698 sampled controls. Same BF_NET=285 BF_RC=336 BF_EC=336 BF_NET285=1 BF_COMPACT=1 BF_SEC=420 with BF_FAST285=1 BF_TRACE285=1 vs 0. All three optimized controls identical to fbase down to joins, calls, atom and gain minima, I/A/G counts. BF_CLIMB285=11 BF_CONTEXT=1 with effective cap 336..337 climbctl exit 0 in 26.8s for 18 rows, heights 5,5, 2400 exact checks. Same inputs without context/fast on mask12 in climbbase, pending. Next run BF_NET=285 BF_NET285=1 BF_COMPACT=1 BF_FAST285=1 BF_TRACE285=1 BF_CLIMB285=11 BF_CONTEXT=1 BF_RC=386 BF_EC=398 BF_SEC=9900 via lab Run mask 3 (climb398). Exclude these rows only if both oriented climbs stop before gain 11. The previous seven transfers have been documented in case285.md. Awake active.

### 2026-12-15 13:56:42 UTC · 310 min elapsed, 170 min to 16:46:40 UTC

Control climbbase.txt exited 0 in 69.9 s for 18 rows at 336..337 through 5, same minima as climbctl.txt (26.8 s). Awake active. Live pow3 through 2600, cube60 through 53.2M, climb398 850M joins. New candidate for squarefree C with coprime endpoints u=A³, v=B³. Derive a=Bα, b=Aβ, h=Cγ, N=abk, C=AB. Endpoint equations force k | α³+β³ and S=α+β < k < 3S/2, so k cannot divide 3S. Coprimality of α,β should then force a prime 1 mod 3 in k, separate from the one in C | ab (equal primes counted with multiplicity). Next formalize via Int.eq_pow_of_mul_eq_pow_odd and ZMod, check 3-adic exception and both signs. Critic still queued behind GPU.

### 2026-12-15 14:03:49 UTC · 317 min elapsed, 163 min to 16:46:40 UTC

SplitF initially substituted the wrong equality for C and then passed after targeting h0. SplitH also passed in guarded scratch builds. New reduction for the application with gcd(s,N)=1. A common prime of u,v divides C, hence ab and N, then E and s by the square identity and U=Ck². Integrated both variants into Proof.lean SHA256 7484307077195F0FBCD71A15A1CBE8A8BDD1A08614DF0C769CC3322EA63A13CE. Starting .\lab.cmd Verify oeis-a256174 (s8full, guarded, mask 12). Check Four.split_primes and Four.squarefree_primes statements and axiom lines before marking verified. Live campaigns and deadline unchanged.

### 2026-12-15 14:11:28 UTC · 324 min elapsed, 156 min to 16:46:40 UTC

Lean-verified. s8fix .\lab.cmd Verify oeis-a256174 exited 0 with peak private 11.23 GB, SHA256 3C3325730AC359FF99194742D34478ED26683E0DB87A4C061ADBA3AD7279D17A. Inspected #print and #print axioms for Boomerang.Four.split_primes and .squarefree_primes. No errors or warnings, only propext, Classical.choice and Quot.sound. For squarefree C and either coprime u,v or gcd(s,N)=1, C|ab and p|C, ab q|N, pq|N for primes p,q ≡1 mod 3 with repetition allowed. Scratch FactorAB failed only on two exploratory #check identifiers and FactorABC then passed with the more general bounds. PowerShell rejected a brace glob in a source lookup, corrected by specifying both directories. Next prove for coprime a,b and u,v a prime 1 mod 3 in N without squarefreeness, via D=gcd(aA,bB) and D²|Ch. Seek coprimality criterion via jet_equality. Awake active, cube60 through 56.2M, pow3 through 2725, climb398 still running at 2.87B joins.

### 2026-12-15 14:18:26 UTC · 331 min elapsed, 149 min to 16:46:40 UTC

Completed cube60 with BF_CUBE=60000000 BF_MIN_S=40000001 BF_WIDE=1 BF_SAVE=1 BF_SEC=16500 via .\lab.cmd Run oeis-a256174, exit 0. The inner-run pass through x=60M took 13311.51 s, 221460898870844 candidates, 366 modular survivors, zero squares. SHA256 1bb12d8cb56f34c183597ad00317332eea130f6e43f4e66442239cfd31a80e90. BF_AUDIT_WIDE=60000000 via lab Run exit 0, audit60.txt. Contiguous nine files, 398629586408277 candidates per enumeration, only the previous hits at s=117 and 1160 with |E|/d=39/16 and 800/369 respectively. Rechecked cube.py (initial lookup of cube_wide.py used the wrong name), gpu_band.py, bounds and rounding. Informal computational proof now excludes all shorter returns with at most four runs through B=60000001. Next run independent GPU cofactor replay via .\lab.cmd Run oeis-a256174 with BF_POWER_GPU=3500 BF_MFROM=1501 BF_CUT=40000000 BF_SAVE=1 BF_SEC=2500 mask 12, log pg35.txt. Compare CPU subranges before raising cutoffs. Awake active.

### 2026-12-15 14:25:47 UTC · 339 min elapsed, 141 min to 16:46:40 UTC

New attempt for 220. BF_REACH220=1 BF_SEC=60 via lab Run mask 12, reachctl.txt exit 0. Reverse prescribed gain and final ray graph for p=11,13,17,5. Verified 15972, 22022, 37026 and 3630 lifted transitions respectively and 78000 exact backward prefixes each (seed 220000+p). At k=38 minimum payments 62,61,48,16 give 187 total, up from 160. After 13 light digits at 11 the state is impossible. Implemented raw dyadic and four odd-prime projected prices in reach220.py. Next compare truncated arithmetic to exact controls, then test GPU at known lengths after pg35. Current through m=3250 on GPU and m=2825 on CPU. 285 crossed 5B joins.

### 2026-12-15 14:31:53 UTC · 345 min elapsed, 135 min to 16:46:40 UTC

Mathematical correction at B=220. Re-deriving the centered projection revealed an old error. For area A=2∫z and centered moment Jc=12∫(t−mid)z the projection gives 4R³E≥3R²A²+Jc², not coefficient 9. Invalidates the old prefix eliminations specific to 220,196 (except independent length-31 argument). Stopped only our new reach38 PID7552 explicitly, exit 1 by request of this audit. Its partial digits and new reach36 as exclusion evidence discarded. Corrected Even220.cs, raw220.py, audit220.py, reach220.py and case220.md. Repository search found this error only on that row. Next BF_REACH220=37 BF_FROM=31 BF_SEC=1200 via .\lab.cmd Run oeis-a256174 to restore those lengths. Raw and independent CPU rechecks as feasible. Other checks such as 285, general arc inequalities, four-run searches and Lean are unaffected.

### 2026-12-15 14:37:58 UTC · 351 min elapsed, 129 min to 16:46:40 UTC

Corrected BF_REACH220=37 BF_FROM=31 BF_SEC=1200 via .\lab.cmd Run oeis-a256174 mask12 exited 0. fix37.txt shows full 31 through 37, both sets of 76 starting digits at 36 and 37, depths 0,12,13,15,16,17,18. At 37 380621897094 generated visits including split retries, 313.535 s. Supersedes withdrawn coverage for 220. Updated case220.md, problem.md. Initial edit hunk duplicated its heading, corrected. BF_FUTURE220=1 BF_FROM=31 BF_REACH220=36 BF_SEC=130 future36 exit 0. At k=36 depth 16 and 4770642558 visits in 5.276 s. Starting BF_FUTURE220=1 BF_REACH220=38 BF_FROM=38 BF_SPLIT=8 BF_SEC=4500 mask12 future38.txt. No need to repeat fix37 without algorithm changes. CPU check fixcpu35 ongoing, CPU cofactor pow3 at 2900, climb398 6.7B joins.

### 2026-12-15 14:47:35 UTC · 360 min elapsed, 120 min to 16:46:40 UTC

BF_REACH220=1 BF_POLE220=1 on mask 12, polectl.txt exit 0. [pole220.py](pole220.py) bounded-loss walk from a finite ray to its first pole with three constrained digits and unrestricted transitions after them. The path price includes only 11 plus otherwise unallocated excess. Checked 16,381 finite-to-pole strings by full 11-adic arithmetic with inverse dyadic states. Starting from ray zero, threshold 180, top valuation 0, 6,789 of 8,192 classes exceed it for loss 3, 4,025 for loss 5 and only 6 for loss 7. Likely useful near the last possible high. GPU test added for the 20-bit window extraction, inversion and table accesses for 32,768 seeded cases. Await end of future38. After independent CPU controls finish split the next CPU cofactor run into 3001–3325 on mask 3 and 3326–3500 on mask 12 so that both fit comfortably.

### 2026-12-15 14:51:23 UTC · 364 min elapsed, 116 min to 16:46:40 UTC

Corrected 38 complete, future38.txt exit 0 after 729.9 s, BF_FROM=38 BF_REACH220=38 BF_FUTURE220=1 BF_SPLIT=8 BF_SEC=4500. Checked the complete ordered list 1–76, each with second interval 1–121. Depth 18, 680,308,418,729 visits including retries. [case220.md](case220.md) and problem.md updated to 39–50 open. Independent corrected C# run BF_EVEN220=35 BF_SEC=1600 fixcpu35.txt exit 0, 31–35 all pending False (last 5,739,714,139 visits, deepest 34). BF_REACH220=2 BF_POLE220=1 poledevice.txt exit 0, 107,266 price comparisons plus 32,768 table tests, 6,906 with result 1000. After ollama list, started a fresh high local gpt-oss:20b critique of the new lookahead and accounting. Test 39 next. Separately, considered tightening the split-prime interval to (6/5,13/10) and combining the squarefree estimates for an exponent 291/104. Check both algebraic deductions.

### 2026-12-15 14:59:52 UTC · 373 min elapsed, 107 min to 16:46:40 UTC

New approach after searching split-prime notes, even quotient conditions, h/C and strict intervals. For coprime a,b and coprime u,v, retain D,H,K,α,β from [split-primes.md](split-primes.md). Set Hh=Dt. The two exact cubics reduce to α³+Ht=K(bt−αβ), β³−Ht=K(at−αβ), while K²−αβ=ts. Thus t is coprime to Kαβ and divides (K−α−β)(α+β+2K). Strip a single possible factor of 3 from Q=(α+β)²−3αβ, take q the gcd of the remainder with K, z=K/q. Then 3(α+β)=zj, 2q<j<3q, and t divides (3q−j)(j+6q). Corrected scratch arithmetic here from 5q² to 8q², since multiplying 2K by 3 gives 6K. Thus h<8q² C. Proposed bound 12N²<q²s⁵ from 54(ab)²≤hs³ and 16xy≤9s². This could control a whole family by the part of N supported at primes 1 mod 3. HeightA Lean draft first failed on a named argument, then compiled as bha2. HeightB compiled with unused positivity hypothesis (bhb). Testing HeightC. These are scratch helper checks only. Other deduction awaiting review: combine the squarefree conic with the graded estimate taking d=rad(gcd(C,ℓ)), d³|g²ℓ, to get N^104 < (48·10^16/2^21) s^291. GPU at 39 through first 3 and 4/1–8. CPU pow33 through 3025.

### 2026-12-15 15:12:31 UTC · 385 min elapsed, 95 min to 16:46:40 UTC

Sharper version: shcd exit 0 (strict interval, cancellation and small odd cases), shde exit 0 (height multiplier and generalization to any common g with 9g∤N), shf exit 0 (56h<N and geometric comparison, unused positivity parameter removed). Began full guarded .\lab.cmd Verify oeis-a256174 at 15:11:20 UTC sharp11.txt. Formulation strengthens numerator_bound to 18N²<q²s⁵ and additionally q≥31 and 162N²<q²s⁵ when 9∤N/gcd(N,ab). Confirmation pending. GPU through first 4 at 39, cumulative 1163.698 s and 666,681,304,412 visits including repeats. CPU rows through 3100 and 3400 in distinct batches.

### 2026-12-15 15:23:10 UTC · 396 min elapsed, 84 min to 16:46:40 UTC

sharp11fix.txt still failed, a second occurrence of the same <m token at line 12189. Found all cases in this section and separated this one too. Narrow CubeA proof cb12a exit 0 for the corrected signed identity, denominator clearing, gcd argument. Added cube_difference, denominator_bound and outer_dvd_bound to the next full verification. New [denominator.md](denominator.md) argument (5) proposes 2^21 N^104 < 48·10^16 H^82 s^291 for H the denominator of N/(ab), allowing repeated factors and even nonprimitive returns. Key simplification for p∤N is v_p(E)≥v_p(D) directly. Verify proof and dependencies separately. Current review by Codex as GPU occupied.

### 2026-12-15 15:33:25 UTC · 406 min elapsed, 74 min to 16:46:40 UTC

BF_INTJET=6 via lab Run finished with exit 0 (jetrank6.txt). At weight 59 the two blocks of 581 and 580 columns have full column rank mod 65521, ruling out a lower weight in this basis for order 6. At 60 the two nullities are 8 and 6. No exponent gain through order 6. Switch to the ratio and integer approximation test in the preceding checkpoint. Verify cube12fix, B=220 k=39, B=285 climb398 and CPU m up to 3500 continue.

### 2026-12-15 15:36:28 UTC · 409 min elapsed, 71 min to 16:46:40 UTC

Lean-verified. .\lab.cmd Verify oeis-a256174, local Lean and mathlib v4.36.0, cube12fix.txt exit 0, maximum private 11237494784 bytes, SHA256 7D5942AE6C80D54433DA29AF64EB17BF0D263255D23A57DB440E631669673964. Inspected printed Four (integers, 0<x,y<s, s²<N, exact equation), numerator_bound and numerator_prime (IsCoprime a b, IsCoprime s (ab), gq|N for all common divisors g, 18N²<q²s⁵ and if 9g does not divide N then q≥31, 162N²<q²s⁵), signed_cube_quotient, denominator_bound (H>0, ab|HN imply 2N⁵<H²s¹⁴), outer_dvd_bound (ab|N). Each reports only propext, Classical.choice, Quot.sound. No errors, warnings or placeholders. This supersedes the failed name collision. denominator.md (5) and ratio.md are separate informal arguments under review. CPU 3001–3500 and 285 climb, GPU 220 k=39 still in progress.

### 2026-12-15 15:40:48 UTC · 414 min elapsed, 66 min to 16:46:40 UTC

ratio19b.txt exit 0, controls including 147 direct dyadic comparisons passed. BF_RATIO=19 BF_BITS=32 checked 5 slopes, 22259 lattice points, 235 eligible, no square. BF_RATIO=100 BF_BITS=512 ratio100.txt running. Independent checker plan: write q'=L/gcd(3,L) and solve d=e z modulo q' first, since z invertible by 3d²+M²z²≡0 and gcd(d,z)≤2. Enumerate via two integer columns and their determinant. For eligible α,β,K,W require (α³+β³+4WK)²−4WK⁴ to be a square directly from the product relation.

### 2026-12-15 15:47:41 UTC · 421 min elapsed, 59 min to 16:46:40 UTC

Shared factors. Valuation split suggested gcd(a,b)gcd(s,a)gcd(s,b) divides both u,v. A stronger direct argument emerged. For G|a,b and S|U,s², cancel S in the return equation. Monic integrality gives G | (E/S)N, so GS|P, G²S|C. We have CA/a²=(h-b)P-hEb and CD/b²=(h-a)P+hEa by CN=Pab, C=Eab-(a-b)P, where A,D are the endpoint brackets. Multiply by E+d(N±s) and subtract dy b⁴ or dx a⁴ as in outer-index.md. Since S|y b², x a², this yields GS|u,v. Taking S=gcd(U,s²) gives S^4 dividing the nonzero integer signedGap(C,E,v-u), hence 9 N^11 S^4 < s^31. Next formalize these statements and their application to the numerator bound. Ratio-search.md drafted and awaiting review.

### 2026-12-15 15:54:16 UTC · 427 min elapsed, 53 min to 16:46:40 UTC

B=285 climb398.txt exit 0. BF_NET=285 BF_NET285=1 BF_COMPACT=1 BF_FAST285=1 BF_TRACE285=1 BF_CLIMB285=11 BF_CONTEXT=1 BF_RC=386 BF_EC=398 BF_SEC=9900 via lab Run. In 7450.2 s, 16125518103 joins, 283845223 refills and 80498 residue controls, no gain 11 at either end for 55 inputs. Positive and negative limits 7,8. Applied after transfer385 in range_checks.py. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 via lab Run part398.txt exit 0. All 43 added exclusions matched exact s, six exponents, both length bounds in the generated 55-line input list. 184 to 141 outstanding. This extension uses the streaming argument and controls, without a full independent midpoint rerun for these charges. CPU cofactors through 3300, GPU 220 in digit 28, Lean shared13 pending.

### 2026-12-15 15:58:33 UTC · 431 min elapsed, 49 min to 16:46:40 UTC

BF_POWER_BAND=3325 BF_MFROM=3001 BF_CUT=40000000 BF_SEC=6200 via lab Run pow33.txt exit 0. 3971.47 s, 23276392263 pairs, 3686200329 J=1, 13150837613 band tests, 3 exact rejections. GPU 374464766932 signed, 0 survivors in this range. Matched every group boundary of 25 for both CPU runs together at 3001–3500 against the completed GPU output. Updated power-large.md and problem.md through m=3500. Shared.md documents formal (1),(2) and the proposed upper divisibility (3). A failed draft command had unescaped backticks, corrected. For p|s,b but p not dividing a and n=0 one must use ν(E)=ν(U), since dN+V is a unit, as in the saved argument.

### 2026-12-15 16:00:12 UTC · 433 min elapsed, 47 min to 16:46:40 UTC

Near-top branch. Fix t=B−s≥1, n=2t+1, c=t(t+1), L=x−y−2E. Then r=x+y, N=s²+ns+c, r²=2s²+4E²+4(L+1)E+L². Also (s²+E)2sr=(s²+E)(3s²+E+2NL)−4NE(ns+c−E), from V=s²−sr+U and the exact return. Squaring gives an octic F(s,E) with leading form s^4 times a binary quartic. Attempt an elementary Runge certificate: find a nonzero integer polynomial Q of degree 7 or larger so s^j Q−FR has degree < j. Make the explicit threshold <60M and check the resultant F=Q=0. This could exclude an entire top strip for all B. Prior search of campaign notes found no such fixed t argument. Prior searches and signed 4-run bound remain valid.

### 2026-12-15 16:04:49 UTC · 438 min elapsed, 42 min to 16:46:40 UTC

New uniform approach for s=B−t with n=2t+1≥3, c=t(t+1), L=d−2E. top4.txt exit 0 BF_FIRST_TOP=1 BF_TOP=4 BF_MINORDER=3 BF_ORDER=3 BF_MARGIN=7 BF_TOP_SAVE=1, 24 small JSON files pending check. Important new argument: fixed (t,L) quartic F(s,E) is irreducible. Its direction polynomial at infinity is p(w)=(w²−2nw+A)^2−4(w²+2) with w=2E/s and A=3+2L. Integer roots impossible mod 4. Two monic quadratic factors would give (w²−2nw+A+u)^2−(vw+q)^2 with integers u,v,q by coefficient comparison; v=2m,u=2(m²−1),m|n, then (m²−1)|2 impossible, m=0 or ±1 checked separately. Any factor of E degree 0 requires a common root s0 of all coefficients; leading E coefficient ((2s+n)^2−4s)((2s+n)^2+4s), and the other side forces 2s0²=2L+1, impossible. Thus an integer multiplier R of T-degree≤7, z-degree≤3 annihilating the 28 forbidden entries among 32 variables gives a nonzero Q(s,E) of degree≤7 with a small value, so Q=0. A resultant then bounds s polynomially in t for every t. Need audit the parity of v,q,u, explain irreducibility via substitution T=1/s and bound the coefficients.

### 2026-12-15 16:13:36 UTC · 446 min elapsed, 34 min to 16:46:40 UTC

Correction superseding the 16:00:12 and 16:04:49 drafts. In r² the linear term is (4L+2)E because 4U=2s²+2E. Both verifier and updated generator now agree and the square exception is 8s0²=4L+1. Read top-gap.md for updated proof candidate s<[8(2(B−s)+1)]^104. BF_VERIFY_TOP=4 via lab passed, 24 JSON certificates t≤4. BF_STRIP=10 passed, BF_FIRST_TOP=11 BF_STRIP=40 in progress. B220 corrected through k=39 (40–50 open), CPU and GPU cofactor replay through 3500 finished, B285 at 141 with two targeted rows still running. Last full Lean SHA256 2449FB530012D767084B632166EA2811DB43393F68560D41EADE2A4A3D5F9692 verified through shared.md (1)–(2). For the latest evidence use log.md after this checkpoint. Continue through 16:46:40 UTC.

### 2026-12-15 16:23:54 UTC · 457 min elapsed, 23 min to 16:46:40 UTC

Full lab Verify strip14.txt exited 1. Two syntax issues, missing `from` and `≤s` parsed as graph notation in the full Mathlib import. Fixed both in Proof.lean and started strip14fix.txt on mask 12. No verification claimed from the failed build. Primary and progression replay match to t=38. The newly written fixed-strip.md contains the reductions and the optional direct check at 1–4. Next run BF_STRIP=25 to check the final polynomial guard at smaller t and audit the quartic proof. AwakeStatus active.

### 2026-12-15 16:25:54 UTC · 459 min elapsed, 21 min to 16:46:40 UTC

BF_REPLAY_STRIP=40 exited 0 (replay40.txt). BF_FIRST_TOP=26 BF_STRIP=40 exited 0 (strip40b.txt), 99642322 candidates and 0 mod-s hits. Comparisons against the initial partial runs match in every t, total 117035814. Final 1–25 recheck in progress. Self-review of top-gap.md after failed critique rederived the quartic by substituting V=s²−sr+U, confirmed the local square discriminant, and checked the scaling bounds at the worst n=3. Independent loop over the indices gave 27 inputs weight sum 294 (min 5), 21 constrained outputs sum 294 (min 9). Varying rectangular supports and the minimum degree for nonmultiplicity through m=23 and z-degree 11 gave no improvement on exponent 104. The determinant estimate uses 10! < 2^22 and d0≤6. Verified monotonicity and lattice coverage in fixed-strip.md against both scripts, including negative slopes and a zero error. Codes share the polynomial bounds. Next check final t=1–25 and the new Lean declarations.

### 2026-12-15 16:28:07 UTC · 461 min elapsed, 19 min to 16:46:40 UTC

Full .\lab.cmd Verify oeis-a256174 via guarded mask 12 strip14fix.txt exited 0, max private 11380322304 bytes. Proof.lean SHA256 A674E18BFFFCD2E120B0938A2FED1008B31A23EB707E94F49AB38D6417EE5CAA. Checked Four at lines 33–39 (0<x,y<s, s²<N, EN²=U(dN+V)), #prints of Boomerang.Four.strip_equations (0<t,N=(s+t)(s+t+1) gives |4E|<s, |L|≤t and the two identities in top-gap.md), strip_no_root (integer w,n,A) and strip_no_quadratics (integer coefficients, n≠0), as well as signed_shared_bound for S>0 dividing xy and s². Each #print axioms reports just propext, Classical.choice and Quot.sound. No errors, warnings or sorryAx. Only these steps of the quartic argument are Lean-verified. The resultant and the search remain informal.

### 2026-12-15 16:30:46 UTC · 464 min elapsed, 16 min to 16:46:40 UTC

critShared.txt local gpt-oss:20b high effort ended by token cap 21500 with no text. After ollama list and ps, started fresh high critique critDenom.txt of (6) in denominator.md. RawLength pending. Investigated changing the quartic variable to 4x+1 using (4x+1)(4y−1)=8s²−4L−1. This lowers total degree to 6 but the smaller coefficient space made the straightforward optimized resultant exponent worse. Fractional weights in the original proof permit exponent 100.8. More promising: shift the denominator to B=s+t, then P=1+T, W=(1−tT)²+Tz, (ns+c)T=n−t²T, with T=1/B and z=E/B. Replacing n by √n in the dilation preserves the O(n⁴) norm. A loop gave 38 inputs and 28 outputs for m=10, j≤3, minimum input total degree 3 and k=31/4, exponents 1486/4 against 1484/4. Plan check B<2^265 n^81. Original proof and 40-gap computations do not rely on this improvement.

### 2026-12-15 16:32:43 UTC · 466 min elapsed, 14 min to 16:46:40 UTC

critDenom.txt high-effort gpt-oss:20b token cap 21500 with no final text. BF_RAW285=11 BF_FROM=11 BF_PRIME=19 BF_DIRECTION=-1 BF_SEC=670 via lab Run gpu1911.txt independent digit replay mask 3 started at 16:30:48, while CPU RawLength is still running on mask 12. Correction to preceding estimate: with z scaled by √n the Sylvester degree term costs 34 and the polynomial norm 61, giving exponent 95, not 81. Revised dilation z→nz instead yields 54+34=88. Saved shift-gap.md, B<2^261(2t+1)^88, provisional. Checked 38/28 positions positive weights sums 1210/4 and 1204/4, input/output factors D^38 and (1024D)^28 equal. Next review after GPU completes.

### 2026-12-15 16:35:42 UTC · 469 min elapsed, 11 min to 16:46:40 UTC

BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 via lab Run mask 3 part139.txt exit 0 in 4.27s. 7651 input, 5530 after prices, 3916 at 285, loss11 removes exactly two of the previous list (s=246, n19=−69, k0=79, k1=80 and s=266, n19=−29, k0=k1=40). No additions, 139 remain. Updated case285.md and problem.md. First two left have losses 10 at 11 negative s=248 and 13 negative s=255.

### 2026-12-15 16:38:19 UTC · 471 min elapsed, 9 min to 16:46:40 UTC

Final full .\lab.cmd Verify oeis-a256174 on Lean v4.36.0 scr15full.txt exit 0, max private 11398610944 bytes. Proof.lean SHA256 F09CF211D6C5CBD496FD563E3D56F3599EB6B2C91B74ECE7FCFB4DA0546AA13E. Checked #print Boomerang.Four.strip_screen over ℤ with Four, t>0 and N=(s+t)(s+t+1), E=2xy−s², L=x−y−2E, n=2t+1, c=t(t+1). Conclusion s divides E(n²E+2c(L−2c)) and the precise quartic identity. #print axioms propext Classical.choice Quot.sound, no errors, warnings, sorryAx or failed pretty print. This statement is Lean-verified. critShift.txt high gpt-oss:20b stopped at 21500 tokens with no verdict. Self-review underway with gap_checks.py. Started independent BF_RAW285=10 BF_FROM=10 BF_PRIME=13 BF_DIRECTION=-1 BF_SEC=410 via lab on mask 3 raw1310.txt.

### 2026-12-15 16:38:57 UTC · 472 min elapsed, 8 min to 16:46:40 UTC

BF_GAP_CHECKS=1 via lab gap16a.txt failed in an added control for t=0. The control substituted N=s², whereas t=0 gives N=s(s+1). This did not affect either search or the proof, which uses t≥1. Fixed the control. gap16b.txt exit 0: symbolic comparison for all t,L gave 29 terms in the original quartic and 35 in the shifted one, input and output weights 1176,1176 then 1210,1204 in quarter units. Positive and negative controls s=28,N=12 passed. Every degree d checked, max exponent 104 then 88. Self-review: A^8 f(T/A,z/A) is an invertible linear substitution on the degree-eight homogenization. There is no degree loss. The scaled inputs have height Dn^(27/4), tail exponents 47/4+11/2=69/4 and Sylvester weights 5d+47−4d≤54. Degree at most 68 costs a further factor n^34. This yields B<2^261(2(B−s)+1)^88. Labeled shift-gap.md informal, linked problem.md. Earlier result at 104 and fixed-strip.md independent.

### 2026-12-15 16:41:05 UTC · 474 min elapsed, 6 min to 16:46:40 UTC

RawLength optional third implementation raw1911b.txt exited 1 at its 2640s guard with TimeoutException incomplete. No evidence from that run, n1911.txt plus gpu1911.txt remain complete. Added replay285.py. For the loss-10 GPU runs it reads paired radix p^7 limbs with different digit calculation using a unit inverse after direct cancellation, changes enumeration order and expands the increment as r(w²+wz+z²). Uses shared host batching, carries, overflow checks and capacity splits. BF_REDO285=13 BF_SEC=235 lab mask 12 redo1310.txt started. First four control subtrees counted in full using direct Python big integers [412,86821,129528,4706] all match. BF_RAW285=10 at p=11 running on the same CPU mask, combined CPU restricted to masks 3 and 12.

### 2026-12-15 16:44:08 UTC · 477 min elapsed, 3 min to 16:46:40 UTC

Closing checks. Counted 143 axiom reports in scr15full.txt, each using a subset of propext, Classical.choice and Quot.sound. git diff --check on the problem flagged seven trailing spaces in current session log/resume entries. Trimmed only session trailing spaces. The first retry under ErrorActionPreference Stop treated a Git line-end warning as an error. Rerun with native return code exited 0. At 220 reach220.py fixes MAXK=39 and requires 4*hi+2<160. First rederive precision for the q_j=4j+2−(2k−59) recurrence including the penultimate and parity checks, extend the 40-row cost storage and validate odd-prime tables before trying k=40. Do not simply override the guard. Recheck first with BF_REACH220=1 and =2, then compare against the previous k=39 command in case220.md. At 285 the first remaining row has s=245, k0=71, k1=82, n11=−70, slack 12. Avoid the broad d=12 envelope without a tighter bound. Check the time and remaining area jointly or split by actual length before a new search. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160 via .\lab.cmd Run oeis-a256174 reproduces the current list.

### 2026-12-15 16:45:40 UTC · 479 min elapsed, 1 min to 16:46:40 UTC

p1310.txt exited 1 TimeoutException incomplete at k=55 after the 525-second limit, no primitive result claimed. Raw plus replay at both primes are complete. Final BF_VERIFY_TOP=4 and BF_GAP_CHECKS=1 through lab Run certfinal.txt and gapfinal.txt exit 0 (24 direct certificates and both complete algebra checks). Combined corollary: any shorter balanced four-run word needs s≥60000001 and B−s≥41, hence B≥60000042. Updated problem.md and fixed-strip.md through B=60000041. A quick trial factor diagnostic of 60000042–60000057 indicates the cofactor criterion could cover a few more adjacent values but stops at the pair 60000044,60000045. No extra claim based on that diagnostic. A possible next exact shortcut beyond this bound is xy|s²N² by EN²=U(dN+V), hence x|(sN)². For each x>s/2 the thin inequality |4E|<s allows at most one y. This suggests a small triangular check of pairs B,s beyond the combined cutoff.

### 2026-12-15 16:46:21 UTC · 479 min elapsed, 1 min to 16:46:40 UTC

Final cross-check before deadline. BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=18 via .\lab.cmd Run oeis-a256174 mask 3 exit 0 (last137.txt). All 137 records matched part137.txt exactly in order and content. Recompared both fixed-gap counts through 40 with total 117035814 and no modular survivors. Verified final Lean hash F09CF211D6C5CBD496FD563E3D56F3599EB6B2C91B74ECE7FCFB4DA0546AA13E. git diff --check returned 0. Tool limitations recorded separately: earlier policy block on the extra isolated Ollama instance was handled using the existing local server, several fresh critiques provided no final text and the affected proofs received adversarial self-review. Incomplete CPU runs at 285 do not count. No paid requests, external submissions or claims of novelty. No change to the full conjecture. Resume instructions and file references are at the top of resume.md.

### Closeout recorded 2026-12-15 18:12:06 UTC

The clock advanced by 1 h 25 min 26 s between the final deadline check and the closeout entry. Goal accounting shows 33,931 seconds elapsed overall. No further research or computation was run during this interval.

Eight-hour research interval completed 2026-12-15T16:46:40Z, 28800 seconds from the logged start. All worker sessions collected. Awake PID 3748 exited at the deadline and .\lab.cmd StopAwake oeis-a256174 plus AwakeStatus confirmed inactive. Current results in problem.md, restart in resume.md. Target open, 220 and 285 unresolved through 300. No automatic continuation.
