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
