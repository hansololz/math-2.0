# Start Boomerang Fractions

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
