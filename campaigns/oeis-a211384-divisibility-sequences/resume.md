# Resume A211384

## 23 hours starting 2026-12-20 08:44:10 UTC

The 82,800-second window ended 2026-12-21 07:44:10 UTC. All jobs finished and the temporary sleep request is inactive.
A211384 only. The conjecture and H3 remain open. At 07:42 UTC
the public tracker still listed five needed leaves and no solution
for them or the root. See the [research log](log.md).

### Results

* The continuous scan through **2,147,500,000** has 2,042,401,644
  composite indices. The only unit jumps among them are 10 and 25.
  [Five later ranges](bridges.md#combined-count-of-complete-blocks)
  contain **763,284,191** more composites, none with a unit jump.
  The total is **2,805,685,835** distinct composites, up **384,168,735**.
  The last endpoint is 3,666,900,000. Gaps remain. The 836 new
  blocks ending at 2,477,000,000 close one earlier gap and reproduce
  the endpoint of both old trajectories. [Python replays of 21 blocks](reproduce.md#selected-block-replays) use the same earlier seeds and lower terms as the native runs.
* The [four-prime argument](high-powers.md#removing-26-sets-of-four-primes)
  gives an upper count of \(O((\log X)^3)\) for odd 643-smooth composite
  jumps. The fourth-power coefficient for 997-smooth jumps is at most
  0.000077648. Two paths checked the 37 new witnesses. The local
  [Lean audit](lean-audit.md#excluded_quartets) now has 151 statements
  verified against Mathlib 4.36.0. The exclusion of 26 sets of four
  primes uses 11 numerical divisibility assumptions. The asymptotic
  counts and the [loss estimates](loss-moments.md) are informal.
* The [70 tests](cutoff97.md#two-more-predecessor-terms) have 20
  successes and 50 unresolved cases. The two new predecessor terms
  only improve the cutoffs. All 50 unresolved cases have no witness
  through 3,863,418,496. The H3 test at \(5q\) still requires
  \(q>2147500000,\ A(q)=7^j,\ j\ge13871,\ A(5q)=7^t,\ t\ge j+13\).

### Where to continue

Read the [queue](queue.md) and the [build and replay notes](reproduce.md#december-20-and-21-continuations).
For H3 the simultaneous prime powers at \(q,5q\) remain a priority.
For the 101-smooth tests the term at 3,850,234,837 is needed in
13 cases. For the earlier 70 tests the next term is 3,863,418,497.
The [3667 endpoint](adjacent-3667.json) is the closest lower seed.
The native builds cover both targets but need new job entries and
capacity checks. The prefix screen still ends at its configured cap.

### Recheck

Run the readiness checks in [README](../../README.md) first.
Keep the local working ledgers and compiled libraries. From the project root
use the following commands with no other heavy worker.

~~~powershell
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 15
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\lab.cmd Memory -PlannedGiB 4
.\lab.cmd GPU -PlannedGiB 1
foreach ($k in 3209,3667,3263,2465,2473) {
    & $py "$dir/adjacent101.py" check $k
    if ($LASTEXITCODE) { throw $k }
}
& $py "$dir/check_ranges.py" --latest
& $py "$dir/next_cutoffs.py" 6
& $py "$dir/audit_cutoffs.py" --latest
& $py "$dir/quartic_extend.py" check ([DateTime]::UtcNow.AddMinutes(3).ToString('yyyy-MM-ddTHH:mm:ssZ'))
& $py "$dir/check_quartic_extra.py" table ([DateTime]::UtcNow.AddMinutes(3).ToString('yyyy-MM-ddTHH:mm:ssZ'))
& $py "$dir/audit_types.py" .local/a211384-dec16/dec21-0649.txt
~~~

## 24 hours starting 2026-12-19 08:12:15 UTC

The 86,400-second session ran to 2026-12-20 08:12:15 UTC.
Only A211384 was active. See the [log](log.md) for elapsed times,
failures and commands. The deadlines in older sections are historical.

The [conjecture and H3](problem.md) remain open. The public tracker
still showed five open terminal goals on December 20 at 07:41 UTC.
The first proof target is the case of two distinct prime factors.
For a jump to a prime power at \(5q\) with \(q>5\) prime, the
[numerical screens](power-transfer.md) require \(q>2147500000\),
\(A(q)=7^j,\ j\ge13871\), and \(A(5q)=7^t,\ t\ge j+13\).

### Results

* The continuous scan through **2,147,500,000** contains 2,042,401,644
  composites. The only unit jumps at those indices are 10 and 25.
  [Six later ranges](bridges.md#combined-count-of-complete-blocks)
  contain 379,115,456 further composites and no new examples.
  The total is **2,421,517,100** distinct composites, an increase of
  **438,270,381** after removing overlaps. The final range ends at
  3,586,500,000. The intervening gaps are open. The two native passes
  and the sixteen Python integer replays share earlier data.
* [Exponent 74](cutoff97.md#the-exponent-74) gives an exclusion for
  \(11\cdot73^{74+665304710j}\) at every nonnegative integer \(j\).
  The [Lean result](lean-audit.md#eleven_73_progression) assumes
  the term at 2,661,218,842 is even. The computation gives 42 modulo
  72. This brings the small-exponent results to 20 exclusions and
  50 unresolved cases. The [two counting methods](joint-periods.md#adding-exponent-74)
  agree at nine decimal places. For the [103 unresolved tests](tail101-results.md),
  no divisor pair up to 3,850,234,836 works.
* The [five-prime argument](sparse-scales.md) limits the number of
  intervals containing small exponent differences for a fixed base.
  The [varying-base bound](varying-bases.md) treats large coprime
  factors with one exceptional set for all primes. These informal
  proofs leave isolated examples open. The two finite growth lemmas
  and the conditional progression bring the [local audit](lean-audit.md)
  to 149 statements in Lean and Mathlib 4.36.0. No tracker toolchain
  check or submission was made.

### Next numerical target

At \(17\cdot73^{99}\) the next missing predecessor divisor is
3,209,158,922. No value has been obtained at this index.
The [pilot bounds](reproduce.md#pilot-near-3209158922) cover only
the last 92 blocks around it. A direct continuation can start at
the end of the [earlier ledger](adjacent-3024.json) at 3,024,300,000.
That route requires 1,849 blocks and a new job entry. To try a
shorter route, extend the partial bounds back to block 30,243 and
compare refined peaks with exact moduli before choosing the two
starting values. Check for a meeting before the requested index.
Neither route is currently running.

### Rechecking this handoff

Use the readiness checks in [README](../../README.md) first.
The continuation archive has 10,735 rows and 1,328 gcd rows.
The large ledgers and compiled libraries remain local. Keep those
files for the Python replays. Read [the next questions](queue.md)
and the [reproduction steps](reproduce.md#december-19-and-20-extensions)
before starting another timed run. The current continuous scan is at
the configured limit of 21,475 blocks. Extending that limit needs a
review of the dependency coverage, native limits and resource plan.

~~~powershell
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 15
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\lab.cmd Memory -PlannedGiB 5
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/continuation.py" match 21475
& $py "$dir/archive_summary.py" 21475
& $py "$dir/extended_bounds.py" 21475
& $py "$dir/check_ranges.py" --latest
& $py "$dir/block_counts.py" ([DateTime]::UtcNow.AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ssZ')) --since-17033
& $py "$dir/next_cutoffs.py" 4
& $py "$dir/audit_cutoffs.py" --extended
& $py "$dir/recovered_limit.py" 7 extended
& $py "$dir/audit_types.py" .local/a211384-dec16/dec20-0741.txt
~~~

## Thirteen hours from 2026-12-18 18:15:06 UTC

Duration 46,800 seconds through 2026-12-19 07:15:06 UTC.
Active campaign A211384. See the [latest entries](log.md) for the progress,
restart commands and any interruptions. The starting position was the
1,508,900,000 prefix and nine later intervals. Lowell and H3 remain open here.

### Results and next steps

At 07:01 UTC on 2026-12-19 the public tracker still had five open
leaves. No solution was listed for them or the root. The work used
self-review, public read-only sources and local computation.
No paid requests or submissions were made. The scheduled scan
stopped normally at block 17,033. The time stop above belongs to
this session only. The boundary replays are complete. No further
work is scheduled.

* The continuous prefix through **1,703,300,000** contains
  1,618,981,710 composite indices. Only 10 and 25 have a unit jump.
  [Seven separate ranges](bridges.md#combined-count-of-complete-blocks)
  through 3,024,300,000 add 364,265,009 composite indices with
  no further examples. Gaps remain. After subtracting 28 overlapping
  blocks the session added **290,856,797** composite checks, giving
  1,983,246,719 in all. The two recurrence paths share earlier data.
  The [new prime counts](block_counts.py) cover every prefix block.
  Python integer replays passed for ten distinct blocks. These include
  the five new targets, both ends of the prefix extension, the block
  with the smallest new composite gap and one block of each overlap.
* The [local Lean audit](lean-audit.md) has 146 statements, up from
  135. The [predecessor restriction](predecessor-pairs.md) rules out
  a prime-power value at every multiple of \(e(2e+1)\) for \(e>1\).
  The [reduced product](reduced-product.md) applies to arbitrary lists
  of factors, without a jump assumption. Numerical hypotheses in the
  progression results remain separate. Verification used Lean and
  Mathlib 4.36.0 locally. The tracker toolchain 4.33.1 was not tested.
* The [70 small-exponent tests](cutoff97.md#results) gave 19 first
  successful cutoffs, including an exclusion at every positive
  multiple of exponent 43 for powers of 59. The remaining 51 are
  undecided. The [joint counts](joint-periods.md#adding-the-cutoff-witnesses)
  give upper coefficients of 0.212737751 for odd 97-smooth composite
  jumps and 0.569276674 for odd 101-smooth composite jumps outside
  \(59^i101^j,\ i,j\ge4\), both multiplying \(\log X\) up to bounded
  error. The latter two-exponent family remains open.
* The [small-exponent argument](small-exponents.md),
  [primorial growth bound](primorial-growth.md),
  [recursive fixed-base estimate](recursive-mass.md) and
  [relaxed example](recursive-example.md) are informal. The last
  shows that minimality outside a set of upper Banach density zero
  still permits mixed jumps of reciprocal sum growing faster than
  \(\log\log\log X\) for a single prescribed prime base at least five.
  No claim of publication priority is made.

Read [the queue](queue.md) and refresh the public status before
further work. The first case of H3 is still a product of two distinct
primes. For the subcase \(5q\), the term at \(q\) would have to be
\(7^j\) with \(q>1703300000,\ j\ge12401\), and the exponent at
\(5q\) must be at least \(j+13\). Another question is whether the
relaxed example survives a polynomial ceiling on log term size.

### Reproduction and restart

Use [the reproduction instructions](reproduce.md) and
the [session log](log.md). The active archive has 6,293 continuation
rows and 840 gcd rows. After the readiness checks the following
commands recheck the handoff from the project root.

~~~powershell
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 15
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
& $py "$dir/continuation.py" match 17033
& $py "$dir/archive_summary.py" 17033
& $py "$dir/extended_bounds.py" 17033
& $py "$dir/check_ranges.py" --current --prime all
& $py "$dir/block_counts.py" ([DateTime]::UtcNow.AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ssZ')) --added
& $py "$dir/audit_cutoffs.py"
& $py "$dir/audit_types.py" .local/a211384-dec16/dec19-0710.txt
~~~

For another authorized timed session use a new UTC cutoff in
`$until`, leaving time for checks. Keep the scratch ledgers, cached
operands and DLLs. The current upper limit is 18,000 blocks. Check
for active workers first. Start only after the resource checks pass.

~~~powershell
.\lab.cmd Memory -PlannedGiB 43
if ($LASTEXITCODE) { throw 'memory' }
.\lab.cmd GPU -PlannedGiB 1
if ($LASTEXITCODE) { throw 'GPU' }
& $py "$dir/continuation.py" extend 18000 $until --gpu
~~~

After a clean pause read the last complete record of
`.local/a211384-dec16/continuation.jsonl`. Use its endpoint divided
by 100,000 for append, match, check and the aggregate scripts. Do
not assume that hitting the time stop reached the requested block.
The [next 101-smooth tests](tail101-results.md) need prefix blocks
17,871 and 17,933 and a separate audit of the native limits above
3.05 billion. The prefix is also short of the next missing operand
at 1,833,439,859 in the \(59^{67}\) test.

## Nine hours from 2026-12-18 07:57:21 UTC

Duration 32,400 seconds through 2026-12-18 16:57:21 UTC.
See the [latest checkpoint](log.md) for progress and restart details.

**Lowell's conjecture and the equivalent form of H3 remain unresolved.**
At 16:35 UTC the public root and five terminal steps still had no
solution listed. This session used self-review, local computation
and read-only research. There was no submission or paid request.

### What changed

* The [continuous scan](continuation.csv) advanced from
  1,458,200,000 through **1,508,900,000**. Among 1,433,752,017
  composite indices the only unit jumps were at **10 and 25**.
  The [prime-power checks](smooth.md) now settle all exponents
  from two onward for 3,192 prime bases, including the exception
  at \(5^2\). The [transfer](power-transfer.md#updated-numerical-bounds)
  reaches \(2\,276\,779\,210\,000\,000\,000\). For \(5q\)
  the minimum exponents of 7 are now 11,694 and 11,707.
* The [nine separate ranges](bridges.md#combined-count-of-complete-blocks)
  have 271.2 million steps and 258,637,905 composite indices with
  no unit jump. Together with the prefix this adds **182,700,000
  indices** and **174,180,065 composite indices** this session.
  The gaps between ranges remain open. Both recurrence passes
  share earlier terms. Five new target blocks also passed full
  100,000-step Python replays with the same input data. The
  final block of the continuous scan passed a sixth replay.
* [Three new exclusions](tail101-results.md#a-third-exact-threshold)
  apply to \(3\cdot101^{48+627574518j}\),
  \(101^2\cdot59^{55+53117540j}\) and
  \(101^2\cdot59^{75+1161341444j}\) for \(j\ge0\).
  The proof uses a common factor of 2 in the first family and
  17 in the others. Of the earlier 108 finite tests, five now
  have exact first successful cutoffs. For the remaining 103
  no pair through 2,956,198,546 suffices.
* The upper coefficients for odd smooth composite jumps are
  [0.001949168](smooth101.md) for \((\log X)^2\) at 101,
  [0.614071210](tail101-results.md) for \(\log X\) at 101 outside
  \(59^i101^j,\ i,j\ge4\), and [0.000385659](high-powers.md)
  for \((\log X)^4\) at 997. These use numerical witnesses.
* [Dyadic increments](upper-growth.md) give \(\log A(n)\le28 n^\sigma\)
  with \(1.224<\sigma<1.225\). For \(n\ge1\,500\,000\,000\)
  the first 15,000 blocks allow the constant \(10^{-6}\).
  The [fixed-cofactor](fixed-cofactor.md) and [ranked cofactor](ranked-cofactors.md)
  arguments give iterated logarithm estimates for mixed prime-power
  jumps. The [two](mixed-example.md) [constructions](pointwise-example.md)
  with varying bases show limits of the relaxed recurrence.
  These are informal arguments. The constructions do not give
  counterexamples to the original problem.
* The local [Lean audit](lean-audit.md) now covers 135 exact
  statements and their axiom reports under Mathlib 4.36.0.
  The progression implications take the computed large-term
  divisibilities as hypotheses. The finite sieve and growth
  inequalities do not formalize the analytic estimates. The
  upstream toolchain was not tested.

### Where to resume

See [the queue](queue.md) and [reproduction notes](reproduce.md).
The next predecessor prime for \(667\cdot101^{51}\) is
2,956,198,547. Ten large modulus computations failed to certify
a shortcut from 2,916,400,000. The [probe](reproduce.md#next-predecessor-probe)
is saved. An alternative is to determine \(A(29\cdot101^4)\).
The required lower operands are now covered. The factor table
and native recovery routines still need review above three billion.
For H3, isolate the typical number of factors left by the ranked
cofactor estimate or seek a relation between the two predecessor
multipliers at \(q\) and \(5q\).

## Thirteen hours from 2026-12-17 17:57:02 UTC

Budget 46,800 seconds through 2026-12-18 06:57:02 UTC. See the
[closing log](log.md) for the final clock and worker status. The
[conjecture and H3](problem.md) remain unresolved. At 06:20 UTC
the public frontier still had five needed leaves. This was a
self-review in the active OpenAI session. No external submission
or paid request was made.

This session added **302,400,000 indices**, including **288,127,650
composites**, across the continuous extension and three new ranges.
The previous 12,296-block digest still matches the extended prefix.

* Both exact recurrences reach **1,458,200,000**. There are
  1,385,453,975 composite indices through this point. The only
  composite unit jumps are at **10 and 25**. All exponents from
  two onward are settled for 3,148 prime bases, including the
  known exception. The [ledger](continuation.csv) and
  [reproduction notes](reproduce.md) give scope and checks.
* The six separated ranges above that endpoint cover another
  139,200,000 steps, with no unit jump in 132,755,882 composite
  steps. The last ends at 2,916,400,000. The intervening gaps
  remain open. The two trajectories share earlier operands.
* Of the two [isolated cases](singleton.md), 4,989,502,919 is
  excluded by 61. At 5,832,799,187, no pair of proper divisors
  works. The unsettled question is a single congruence on
  \(A(5832799186)/(3A(2916399593))\).
* [Larger divisor tests](tail101-results.md) exclude two more
  progressions of exponents. For 34 other cases no pair of divisors through
  10,510,100,500 suffices. The 13 one-parameter families together
  with the earlier 97-smooth cases give at most
  \(0.621888575\log X+O(1)\) candidates outside the joint family
  \(59^i101^j,\ i,j\ge4\). The [joint family](smooth101.md)
  can still contribute a quadratic term in \(\log X\).
* [Reciprocal sums](jump-mass.md) of jumps to prime powers are
  \(O(\log\log X)\). This informal proof gives a stronger estimate
  for any fixed prime base. It cannot exclude an isolated jump.
* For a putative H3 jump at \(5q\) with \(q>5\) prime the
  current necessary conditions include \(q>1458200000\),
  \(A(q)=7^j,\ A(5q-1)=7^t-1,\ j\ge11482,\ t\ge j+13\).
  The [growth proof](ap-record.md) uses a prime supply verified
  by computations and an analytic bound. Its finite implication,
  including the gap 13, is among the [128 local Lean checks](lean-audit.md).
  The numerical premises and analytic arguments are outside Lean.
  Local Lean is 4.36.0 and the public revision pins 4.33.1.

Next follow [queue.md](queue.md). A future extension starts with
14,582 complete blocks. Keep the current archive and scratch inputs
immutable while checking. Use the new GPU residue filter only after
its controls and respect the memory guard. Use the exact old endpoints
in the reconstruction commands even after extending the prefix.

## Earlier sessions

## Eight hours on 2026-12-17

The requested session started at 08:44:20 UTC for 28,800 seconds,
with a deadline of 16:44:20 UTC. See the [closing log](log.md) for
the final clock. No workers remain, and the temporary sleep request
is inactive. There were no submissions or paid requests.
The [conjecture and H3](problem.md) remain open.
Read the [next questions](queue.md) before choosing a new calculation.

* The continuous paired recurrence now reaches **1,229,600,000**.
  The only composite unit jumps through there are **10 and 25**.
  [Additional records](continuation.csv) cover 155,600,000 indices.
  The [three separate ranges](bridges.md) cover 65,400,000 further
  indices. There is no assertion that the intervening gaps were checked.
* The [prime screens](power-transfer.md#updated-numerical-bounds) and
  [explicit growth proof](ap-union.md) give a concrete target for H3.
  For a candidate \(n=5q\) it is necessary that \(q>1229600000\),
  \(A(q)=7^j\), \(A(5q-1)=7^t-1\), \(j\ge10661\), \(t-j\ge11\).
  The two fixed-ratio growth inequalities use 21,426,472 primality
  certificates for the large finite intervals and a published estimate
  above them. [Small multipliers](multipliers.md) and the [restriction
  on scales](windows.md) do not exclude an isolated example.
* The [reconstruction at \(59\cdot73^4\)](bridges.md) removes a whole
  family. The five [97-smooth families](smooth-count.md) give an upper
  count \(0.227911722\log X+O(1)\) for odd composite jumps with this
  support. The next two [101-smooth terms](smooth101.md) miss a
  factor of 3 but give an improved coefficient **0.002201837** for
  \((\log X)^2\). For additional one-exponent families and the two
  remaining singletons, see [the enumeration](tail101-results.md).
* The [prime-power witnesses](smooth.md) now settle every exponent
  at least two for 2,916 prime bases. The first open powers of 2 and
  59 are \(2^{41}\) and \(59^{13}\). The new [periods](period-bank.md)
  exclude more exponents but miss these two.
* [Lean verification](lean-audit.md) succeeded for 116 exact statements
  locally with Lean and Mathlib 4.36.0. Five statements were added in
  this session. The finite counting, divisor and interval implications
  have computational or analytic premises where stated. Numerical
  recurrence data and analytic estimates have no Lean verification
  claim. Review was by the same agent.

## Reproduction and restart

From the project root use the [reproduction commands](reproduce.md).
Check the metadata, the archived residues and the proofs before launching
any new search. For a new timed run use a fresh cutoff and sleep request.
The paired ledger in .local/a211384-dec16/continuation.jsonl ends at
block count 12296. The first unscanned index is 1,229,600,001.
No background scan needs resuming. To extend the same ledger later,
keep the immutable inputs, check host and GPU headroom and run

```powershell
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 7
.\lab.cmd Memory -PlannedGiB 39
.\lab.cmd GPU
& $py "$dir/continuation.py" extend 12300 $until
& $py "$dir/continuation.py" progress 12300
```

Use the completed count in the progress command. The script's export
mode protects existing CSVs. Preserve and compare the old prefix in a
new export before changing the published endpoint. Extending four
more blocks is optional. The simultaneous identities in the queue are
the main proof target.

## Earlier sessions

Everything below is historical.

## 2026-12-16 18:40:07 UTC - Thirteen further hours on A211384 (1 min elapsed, 778 min left)

New session started 2026-12-16T18:39:02Z for 13 more hours (46800 seconds), deadline 2026-12-17T07:39:02Z. A211384 alone. The research and checks below are complete. No scientific worker needs restarting. See the last entry in [log.md](log.md) for the closing time and awake status. Treat all instructions below “Earlier run” as historical.

## Current handoff

Lowell's conjecture and H3 remain open. Start with [the result table](problem.md) and [next questions](queue.md). No external submission or claim was made.

* [The full recurrence records](twin.csv) now end at 1074000000. Both algorithms agreed. They share lower operands. The two composite unit steps remain 10 and 25. The separate shifted predecessor screen stops at 268500000. Under the prime and prime-square screens the mixed prime-power case through 1074000000 squared reduces to a product of two primes. The least unresolved pure exponents at 2 and 59 are 41 and 13.
* [Smooth-index bounds](smooth-count.md) use the paired terms and the completed [prime period checks](prime-periods.md). All 145 new witnesses were replayed, as were the three smaller sparse archives. Two methods agreed on the exact pure-power fractions. The updated 97-smooth coefficient is 0.283492. The 0.284619 output of the standalone lift script uses the earlier pure-59 estimate.
* [The Lean audit](lean-audit.md) contains 111 exact types. The native verification passed with the expected axioms in verify14.txt. Neither the full conjecture nor the numerical scans have Lean proofs. The [cover criterion](covers.md) is informal, with an external smooth-number theorem. Eight separate requests for high-effort local review returned no completed response. The log records adversarial self-review and the independent arithmetic checks.
* For a fresh session follow the project readiness instructions and recheck public status before pursuing H3. For the density branch, the concrete two-prime question is whether the edge sum in (1) of [covers.md](covers.md) can be finite after removing a set of primes of finite reciprocal mass. Six measured bands are only finite evidence.

## Quick local checks

Run from the project root in a separate PowerShell after the resource checks. These use the campaign archives without rebuilding the multi-hour cache. Check each exit code. Full inputs, time cutoffs and regeneration commands are in [reproduce.md](reproduce.md).

```powershell
.\lab.cmd Memory
(Get-Process -Id $PID).ProcessorAffinity = 3
$env:LEAN_NUM_THREADS = '1'
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
& $py "$dir/archive_summary.py"
& $py "$dir/check_covers.py"
& $py "$dir/check_prime_periods.py"
& $py "$dir/period_crt.py" --combined
.\lab.cmd Verify oeis-a211384
```

Retain the earlier interrupted ledgers, the original first 500 binary blocks, flags, packed inputs and completed ledgers in the two local scratch directories. There is no outstanding search ledger to resume.

## Earlier run


Active session from 2026-12-16T08:16:04Z for nine more hours (32400 s) until 2026-12-16T17:16:04Z. See log.md for latest checkpoints. First task is the p=5 simultaneous power test in queue.md. No authority to post or submit.

### Checkpoint at 14:44 UTC

The [audited proof](lean-audit.md) now has 92 checked theorem statements,
including three more in [the power argument](power-gaps.md).
See [growing-cutoff.md](growing-cutoff.md) for the semiprime limitation.
The two recurrence and H3 passes agree through 268500000. The shifted
perfect-power search found exactly ten hits, all at indices through
115. Newest results and unsuccessful attempts are in [log.md](log.md).

The active recurrence extension is stream.py stream 5029 with prefetch
ending by 16:55 UTC. auditstream.py has finished blocks [2685,2697),
is checking [2697,3730) and [3730,4510), and needs [4510,5029) next.
After that run stream_records.py --write, --match and no arguments
and smooth_stream.py with a UTC cutoff. See [reproduce.md](reproduce.md)
for the root launch commands. Preserve the ignored data for resumption.

### Earlier checkpoint at 13:03 UTC

The [statement audit](lean-audit.md) now covers 89 statements. The
[new growth estimate](progressions.md) combines a formal implication
with an external theorem on primes. See [gap.md](gap.md) for the
determinant bound that handles coprime moduli. The odd 97-smooth
reduction has passed its initial check, with seven families still to
investigate. See check_smooth97.py and the latest log.

The first 200M density pass is complete. Its wrapper reported a process
exit-code error, and resuming the full ledger directly passed. The
second density calculation is active. The shifted and independent jobs
below continue. In addition stream.py is extending the direct test to
502900000 to reach the predecessor factor of 83 times 59 to the fourth.
Both passes need to agree on every block before extending the claimed
bound. The segmented verification in auditstream.py has completed
blocks [2685,2697). Its next interval begins at block 2697. Reuse
the four active processor slots. Check the transcripts, remaining time,
pause markers and actual processes before restarting any command.

```powershell
$w = '.local/a211384-dec16'
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 3
.\lab.cmd AwakeStatus oeis-a211384
& $py "$dir/stream_records.py" --pilot
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$w/watch-stream.ps1" -Stage stream -Blocks 5029 -UntilUtc 2026-12-16T16:55:00Z
```

The pilot wrapper audit.ps1 takes -Stage auditstream -First 2685
-Blocks 2697 -Stride 1 -Mask 4 -UntilUtc 2026-12-16T13:18:00Z.
For later jobs use the intervals and UTC stops in the subsequent log,
without duplicating active work. Once all jobs are done check
stream_records.py --write and --match. Recheck the two complementary
density ledgers and the archived extension, then finish the status
update and stop the sleep request.

### Earlier checkpoint at 11:39 UTC

The [new argument](acceleration.md) and the fixed-cutoff limitation at
indices 5q passed local Lean 4.36.0 with the usual axiom checks. See
[log.md](log.md) at 08:44 UTC. Both H3 and the full target remain open.
The [sieve](sieve.md) and [factor-count bounds](jump-factors.md)
passed the integrated build and axiom checks at 09:22. Two independent
informal arguments concern [the factor deficit](deficit.md) and
[all terms](all-factors.md). Check the log for the later cutoff proof.

The two passes agree through 200 million and wide_records.py passed
all archive checks. The direct pass to 268.5 million completed at
11:13 UTC. The independent pass is checking the extension. There is
also an all-index test of the shifted power premise in shifted.py.
Each saves one checkpoint per 100000 terms. Use the following
from the project root only within the active window. Check first for
a running worker and any exception in the latest transcript. The
independent replay has its own resume ledger. It uses a single CPU
thread and the same two-processor affinity mask as the previous run.

```powershell
$w = '.local/a211384-dec16'
.\lab.cmd AwakeStatus oeis-a211384
Get-Content "$w/independent-113743.txt","$w/shifted-111405.txt","$w/hybrid-113748.txt" -Tail 2
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$w/watch.ps1" -Stage independent -Blocks 2685 -UntilUtc 2026-12-16T15:30:00Z
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$w/watch.ps1" -Stage shifted -Blocks 2685 -UntilUtc 2026-12-16T16:55:00Z
```

After the extended replay passes, run wide_records.py --extra --write,
--extra --match and --extra using the project venv and CPU affinity 3.
The CRT experiment is the new one-prime refinement in [density.md](density.md).
Use the following only after the archive checks, with appropriate UTC
cutoffs for the remaining time. The two stages are sequential. Check
for other workers and files requesting a pause first.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$w/track-crt.ps1" -Program hybrid -UntilUtc 2026-12-16T14:10:00Z
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$w/track-crt.ps1" -Program certify_density -UntilUtc 2026-12-16T16:55:00Z
```

Then aggregate.py --overlap --export and --overlap --compare. Keep the
100M density result until both computations agree and the CRT argument passes
review. The previous runs and their exact steps are below.

## Previous session

The user requested a 12-hour run, starting 2026-12-15T19:38:06Z and ending
2026-12-16T07:38:06Z. The full 43200 seconds elapsed. The desk confirmed
release at 07:37:54 UTC. Sleep prevention is inactive and no research
jobs remain. See the [last log entry](log.md). No submission or publication.

## Current results

The [problem summary](problem.md) distinguishes the open goal from the
partial proofs. The exact recurrence was checked through 100000000 with
only the two expected composite jumps. The H3 hypotheses never all held
in that range. See [power-transfer.md](power-transfer.md) for the simpler
equivalent statement of H3 and the exponent exclusions, [smooth.md](smooth.md)
for infinite families and the limits of the gcd test, and [queue.md](queue.md)
for the next proof questions.

## Restart

Check the public tracker and pending work first. Run these from the
project root in a fresh shell with the [project resource limits](reproduce.md).

```powershell
.\lab.cmd List
.\lab.cmd Run oeis-a211384
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
& $py "$dir/check_records.py"
& $py "$dir/check_obstruction.py"
.\lab.cmd Verify oeis-a211384
```

The local proof uses Lean 4.36.0. Its 46 printed axiom reports contain
only subsets of propext, Classical.choice and Quot.sound. The tracker
pins 4.33.1 upstream. Neither the root nor H3 was proved.

The ignored local cache in `.local/a211384-run/table` holds about 27.6 GB
of generated data for reuse. Cleanup was blocked by automatic review.
On this workspace, `archive.py` compares the two completed manifests,
and `check_obstruction.py --table` rechecks the two hard powers.
No fresh computation of the entire sequence is needed to resume proof
work. See [reproduce.md](reproduce.md) for the full replay in a separate
workspace and the short checks that use only archived results.

The operation deadlines in older log entries and in `extend.ps1` belong
to this session. They do not authorize a new run or another claim.
