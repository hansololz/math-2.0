# Reproducing the A211384 results

Run these blocks from the project root in Windows PowerShell. The original
run used 64-bit Python 3.15.2 with SymPy 1.14.0, little-endian data,
and local Lean and Mathlib 4.36.0. Run the project readiness checks in
[README](../../README.md) first. Do not disable Python assertions.
The commands here perform local computations. They make no tracker claims
or submissions.

## Memory checks

Use `.\lab.cmd Memory` before launching workers. The scan, replay and
verification workers call [check_memory](memory_guard.py) at their block
checks and before large allocations. A memory stop raises `MemoryError`
with both readings. Keep completed records and retry the same range when
there is enough headroom and time. Check the last complete record before
restarting after a power loss. A partial final line needs separate review.

For the native routines, [map_input](mapped_input.py) uses the CPython
buffer API to pin read-only inputs to the lifetime of their pointer table.
The 500 retained blocks total 25.48 GiB. Windows [charges a copy-on-write
view against system commit](https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-mapviewoffile)
for the whole view. Keep these files immutable throughout a run. Only
scratch and output buffers need writable storage.

## Short checks

The following commands need no precomputed sequence cache. On the
16-logical-processor machine used for the audit, the process affinity
mask 3 limited this PowerShell process and its local children to two
logical processors. Adjust the resource controls for other machines
according to the project research instructions. Use a separate shell
so the process settings go away on exit.

```powershell
$dir = 'campaigns/oeis-a211384-divisibility-sequences'
$py = '.\.local\venv\Scripts\python.exe'
(Get-Process -Id $PID).ProcessorAffinity = 3
$env:OMP_NUM_THREADS = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$env:LEAN_NUM_THREADS = '2'
Remove-Item Env:A211384_BLOCKS -ErrorAction SilentlyContinue
.\lab.cmd Run oeis-a211384
& $py "$dir/check_records.py"
& $py "$dir/archive_summary.py"
& $py "$dir/check_covers.py"
& $py "$dir/check_obstruction.py"
& $py "$dir/exponents.py"
& $py "$dir/extended_bounds.py"
& $py "$dir/check_smooth.py" --logic-only
& $py "$dir/aggregate.py"
& $py "$dir/aggregate.py" --valuations
& $py "$dir/wide_records.py" --extra
& $py "$dir/shifted_records.py"
& $py "$dir/check_smooth97.py"
& $py "$dir/check_mixed_orders.py"
& $py "$dir/check_gap.py"
& $py "$dir/coprime_gap.py"
& $py "$dir/stream_records.py"
& $py "$dir/twin_records.py"
& $py "$dir/special_records.py"
& $py "$dir/binary_witness.py"
& $py "$dir/check_prime_periods.py"
& $py "$dir/bridge_records.py" bridge
& $py "$dir/bridge_records.py" fifth
& $py "$dir/period_bank.py"
& $py "$dir/density_bank.py" 4
& $py "$dir/check_density_bank.py"
& $py "$dir/check_progressions.py" check
& $py "$dir/mixed_crt.py"
& $py "$dir/bridge_records.py" mixed59
& $py "$dir/reset59.py" check
& $py "$dir/period_crt.py" --combined
& $py "$dir/check_high_powers.py"
& $py "$dir/check_quartic.py"
& $py "$dir/check_additional.py"
& $py "$dir/check_lift.py"
& $py "$dir/check_pairs101.py"
& $py "$dir/audit_pairs101.py"
$n = 21475
& $py "$dir/continuation.py" check $n
& $py "$dir/archive_summary.py" $n
& $py "$dir/extended_bounds.py" $n
& $py "$dir/check_ranges.py" --current --prime all
& $py "$dir/block_counts.py" ([DateTime]::UtcNow.AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ssZ')) --added
& $py "$dir/audit_cutoffs.py"
& $py "$dir/check_ranges.py"
& $py "$dir/bridge_records.py" pair101
& $py "$dir/check_tails101.py" check
& $py "$dir/check_tails101_orders.py" check
& $py "$dir/check_tails101_orders.py" second
& $py "$dir/check_more101.py" check
& $py "$dir/audit_more101.py"
& $py "$dir/safe101.py" check
& $py "$dir/ap_bounds.py"
& $py "$dir/ap_growth.py"
& $py "$dir/check_harmonic.py"
& $py "$dir/check_triple.py"
& $py "$dir/aggregate.py" --overlap
$env:A211384_UNTIL = [datetime]::UtcNow.AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ssZ')
& $py "$dir/check_tail.py"
Remove-Item Env:A211384_UNTIL
```

Check the exit status of each command. [archive_summary.py](archive_summary.py)
checks all 10740 blocks together. The SHA-256 of the concatenated raw
32-byte block digests, in order from index 1, is
`b3537b33eec7cf6d9db605cb6237b363962de91a05bed892404ea86cb8a581ae`.
An independent count by sieving floor quotients gives 54412335 primes,
1019587664 composite indices and 3513 prime squares through 1074000000.
The checker also matches the list of prime powers above 100000000 to
the four residue files, recomputing each gcd with a short literal prefix.
It treats the saved residues and block summaries as inputs.

With the argument 21475, the same aggregate check reaches 2,147,500,000.
The ordered digest is
`ffa628d873ca2e7b8583f0294d689a65f4849622982c73c0404884a212caafd4`.
This gives 105,098,355 prime indices, 2,042,401,644
composite indices and 4,792 prime squares. The
3,741 complete base checks include the exception at 25. This digest
covers only the continuous prefix. [block_counts.py](block_counts.py)
uses an odd-only sieve to count primes and prime squares separately
in all 21,475 blocks and checks the compositeness of the available
minimum-gap locations. The `--added` option compares two previous
handoffs, checking the minimum recorded gap across the 3,051 new
blocks and the count of 290,856,797 new composite indices. The [range check](check_ranges.py)
with `--latest` handles all later intervals. It compares the 970
overlapping records to the prefix and counts
each once. The two checks use the stored gaps as inputs.

The baseline computes every
term through 10000 using all proper divisors. To compare against an
existing local copy of the [OEIS b-file](https://oeis.org/A211384/b211384.txt),
pass its path as the single argument to `check.py`. This run used
`.local/selection-1215/audit19bfile`.

The block replay in [check_tail.py](check_tail.py) computes and checks
400000 terms, including a simulated restart. It checks two retained
blocks and two regenerated blocks against [verification.csv](verification.csv)
in a temporary directory. It should end with agreement through block 4.

[check_records.py](check_records.py) recomputes the number of primes,
prime squares and basic H3 indices for all 1000 blocks by an odd sieve
and inclusion-exclusion. It checks the lists and modular witnesses.
It also computes the first 10000 terms by updating the moduli at all
multiples of each new index. This checks the predecessor side of all
962 gcds and both sides when the prime power is at most 10000.
[exponents.py](exponents.py) verifies integer comparisons from the
recorded bit lengths. The other short checks recompute the reduction
on the 459 smooth representatives and the totals for both sets of 875
density classes. These checks use archived numerical inputs. A digest or
a total alone does not certify a recurrence, a gcd or a class probability.

## Formal check

```powershell
.\lab.cmd Verify demo -PlannedGiB 22
$report = '.local/a211384-audit.txt'
.\lab.cmd Verify oeis-a211384 -PlannedGiB 22 *> $report
if ($LASTEXITCODE -ne 0) { throw 'Proof verification failed' }
& $py "$dir/audit_types.py" $report
```

Expect exit 0. The output is large because [Proof.lean](Proof.lean)
prints the actual theorems as well as their axioms. Inspect the matching
statements and all 149 axiom reports. The [local statement audit](lean-audit.md)
records the types and axiom groups for comparison. The run used only subsets of
`propext`, `Classical.choice` and `Quot.sound`. Small table evaluations,
including `Lowell.value625`, use kernel computation. Allow substantial
memory for this step. The root conjecture and H3 remain unproved.
`Lowell.h3_iff` verifies an equivalence. The names `PrimeScreen`,
`SquareScreen` and `LeastScreen` denote explicit finite assumptions.
`progressionSupply` is a prime-count hypothesis.
`commonBound` is an unproved bound on common factors at coprime indices.
The tracker [upstream toolchain](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/lean-toolchain)
is 4.33.1. This is a local 4.36.0 check.

## Full numerical replay

This is a multi-hour computation. Use the short-check shell settings,
run stages serially and start with a fresh scratch area under
`.local/a211384-run`. The retained first half occupies 27.36 GB, plus
masks, manifests, temporary memory and the page file. The scan pauses
if less than 50 GiB of disk space remains. Use a fresh checkout or
separate workspace if there are previous scratch files to preserve.
Keep the campaign CSVs in place. The checks compare them to the new run.

Set `$until` to an absolute UTC cutoff within the available research
window. Use the format `yyyy-MM-ddTHH:mm:ssZ`. Confirm each stage has
reached its intended endpoint before starting the next one. Some
programs return after a time cutoff with the last completed block
saved. Check the counts in addition to exit status. To resume,
repeat the same command with the same bounds and an updated authorized
cutoff. The historical [extend.ps1](extend.ps1) includes the original
session deadline. The direct commands below avoid that expired date.

```powershell
$until = Read-Host 'UTC cutoff for this replay in yyyy-MM-ddTHH:mm:ssZ format'
$env:A211384_UNTIL = $until
$env:A211384_KEEP = '500'
$env:A211384_BLOCKS = '1000'
.\lab.cmd Run oeis-a211384
Remove-Item Env:A211384_BLOCKS, Env:A211384_KEEP, Env:A211384_UNTIL
& $py "$dir/confirm.py" 1000 $until
& $py "$dir/archive.py"
```

The scan and confirmation must both reach 100000000. The archive
comparison expects 5761455 primes, 1229 prime squares and a 9217-bit
last value. The SHA-256 of the regenerated LF-format CSV is
`fdce350928752a91d7b9cd380c48430774c398c1219735d067bb4bfc40bf04eb`.
The first pass uses [scan.py](scan.py) and [power_sieve.py](power_sieve.py).
The second pass [confirm.py](confirm.py) checks the retained half and
regenerates the streamed half. It compares all block hashes and checks
the prime powers with a separate exact root algorithm.

### Masks, families, and H3

```powershell
& $py "$dir/masks.py" 500 $until
& $py "$dir/tail_flags.py" $until 1000
& $py "$dir/check_families.py" $until
& $py "$dir/smooth.py"
& $py "$dir/check_smooth.py" $until
& $py "$dir/check_orders.py"
& $py "$dir/first_factor.py" 100 $until
& $py "$dir/check_first.py" 100 $until
& $py "$dir/antecedent.py" 1000 $until
& $py "$dir/check_antecedent.py" 1000 $until
& $py "$dir/check_obstruction.py" --table
```

The masks are needed for the last two steps and for the density
computations. The last two commands compare the 19783 surviving H3
indices before the power test, zero hits and 962 unrestricted prime
bases with their gcds. To rediscover the witnesses,
`families.py $until` and `orders.py 1000 $until` create their respective
CSVs only when absent. Use a separate copy for such a run. The
`--export` options on other scripts likewise create new archives.

### Density

```powershell
& $py "$dir/hybrid.py" 500 50000 997 500 $until main
& $py "$dir/certify_density.py" 500 50000 997 500 $until main
& $py "$dir/aggregate.py" --compare
& $py "$dir/hybrid.py" 1000 100000 997 2500 $until valuations
& $py "$dir/certify_density.py" 1000 100000 997 2500 $until valuations
& $py "$dir/aggregate.py" --valuations --compare
```

These compare against [density.csv](density.csv) and
[density-100m.csv](density-100m.csv). See [density.md](density.md) for
the exact arithmetic and independence argument. The final scripts
import helpers from `density.py` and `sides.py`. The separate exploratory
runs of these programs, `estimate.py` and `tree_bound.py` can be skipped.
The simulations supply no proof evidence.

## Extension above 100 million

Use the same shell variables and the completed 100 million run including
masks. The formulas below assume 64-bit little-endian Windows, the local
Lean 4.36.0 installation and its static GMP library. The C files declare
the relevant GMP ABI in [wide.c](wide.c). Inspect the source before
compiling and run only in this environment. No additional package is
required. Use a fresh scratch directory for an independent run. Preserve
any ledgers needed for resumption. The packed lower operands alone need
57,013,285,114 bytes, in addition to the earlier table and ledgers.

```powershell
$w = '.local/a211384-dec16'
New-Item -ItemType Directory -Force -Path $w | Out-Null
$t = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH = "$t/bin;$env:PATH"
foreach ($src in 'wide','shifted','check_gap','auditstream') {
    $dll = if ($src -eq 'auditstream') { 'auditstream537' } else { $src }
    clang -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/$dll.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $src" }
}
```

Use an unexpired UTC cutoff for each stage. A block contains 100000
terms. The second stage below authenticates the 50M prefix, reconstructs
50M through 100M and first keeps differences only through 100M.
The refill stage adds differences from 100M through 134.3M against those
commitments. The 268.5M run then uses no additional difference files.

```powershell
& $py "$dir/wide.py" pilot 1000 $until
& $py "$dir/wide.py" extend 2000 $until
& $py "$dir/check_wide.py" independent 2000 $until
& $py "$dir/wide_records.py" --match
& $py "$dir/wide.py" refill 1343 $until
& $py "$dir/wide.py" extend 2685 $until
& $py "$dir/check_wide.py" independent 2685 $until
& $py "$dir/wide_records.py" --extra --match
& $py "$dir/shifted.py" shifted 2685 $until
& $py "$dir/shifted_records.py" --match
& $py "$dir/cross_wide.py"
```

The two recurrence implementations must agree block by block. The shifted
calculation also checks the H3 tests independently from 100M and records
the perfect powers among all predecessor terms plus one. Use the following
after the above checks for the odd smooth result, the determinant bounds
and the 200M density calculation. The last one uses only the data up to
200M and can be performed as soon as that archive is checked.

```powershell
& $py "$dir/smooth97.py"
& $py "$dir/check_smooth97.py" $until
& $py "$dir/mixed_orders.py" 1000000 $until
& $py "$dir/check_mixed_orders.py" --table
& $py "$dir/gap_bound.py" $until
& $py "$dir/check_gap.py" $until
& $py "$dir/coprime_gap.py" $until
& $py "$dir/leaf_check.py"
& $py "$dir/hybrid.py" 2000 100000 997 2500 $until overlap
& $py "$dir/certify_density.py" 2000 100000 997 2500 $until overlap
& $py "$dir/aggregate.py" --overlap --compare
```

See [gap.md](gap.md) for the two independent modulus calculations and
[smooth97.md](smooth97.md) for the reduction from arbitrary exponents.
The density checker reads the first 1000 rows of the independent
extension ledger and all masks from the two original halves.

### Streaming above 268.5 million

The two following stages regenerate later cofactor blocks in memory.
The first uses a smallest-prime-factor sieve, gcds, exact division and
rounding by quotient. The second uses segmented factorization, GMP LCMs
in the opposite order and positive increments from remainders. Both
authenticate the same earlier operand blocks. The prime and prime-square
tests compare GMP perfect powers in the first pass with a modular filter
and exact Python fallback in the second. For the fast filter the sum of at
most 1024 products of unsigned 32-bit words and weights less than 2^20
fits in 62 bits. The choice of test primes affects speed only.

```powershell
& $py "$dir/stream.py" stream 5370 $until
& $py "$dir/auditstream.py" auditstream 2685 5370 $until
& $py "$dir/stream_records.py" --match
& $py "$dir/smooth_stream.py" $until
```

The optional --prefetch on the first command uses a second thread for
lower operands. It retains the current input buffers until the block
is complete. For independent checks of disjoint intervals, the bounds
on the second command are inclusive at the start and exclusive at the
end, in zero-based blocks. Each block uses the previous recorded
terminal value as a proposed seed. The archive checker links each seed
to the actual preceding result and verifies coverage before allowing
an export. Each group resumes from its own last completed block.

### Three moduli and the paired extension

Use the same shell settings, scratch directory and toolchain as above.
Build the new libraries in that scratch directory. The optional direct
path assumes 64-bit little-endian GMP limbs without nails. The second
pass still uses ordinary GMP import and export in bytes.

```powershell
foreach ($src in 'wide','auditstream') {
    $flags = if ($src -eq 'wide') {'-DDIRECT_LIMBS'} else {'-DSEGMENTED'}
    clang $flags -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/${src}1074.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $src" }
}
clang -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/check_gap.c" -o "$w/check_gap1006.dll" -L "$t/lib" -lgmp -fuse-ld=lld
if ($LASTEXITCODE -ne 0) { throw 'Build failed for check_gap' }
& $py "$dir/triple_sieve.py" $until 28470 --check
& $py "$dir/triple_support.py" $until 28470
& $py "$dir/triple.py" $until
& $py "$dir/check_triple.py" $until
```

Use a fresh scratch directory with the prepared input tables and ledgers
for a new calculation. With existing interval ledgers, the first two
commands check already completed records and resume if needed. The
generation step compares the result to [triple.json](triple.json).
The checker reconstructs every required cofactor term in a separate
calculation. See [three-moduli.md](three-moduli.md) for the finite
reduction. Without a deadline the checker tests the integer certificate
alone, assuming the input moduli and their bounds.

The next two-pass calculation uses the lower table and regenerates
additional blocks in memory. For index block \(i\) and prime divisor
\(p\) the cofactor block is \(\lfloor i/p\rfloor\). For \(i<10740\)
all \(p\ge23\) use the first 500 retained blocks. For the other primes
the program recursively requests each needed block, checks its digest,
and keeps the corresponding buffer alive until both readers finish.
The two passes use different factorizations, LCM calculations and rounding
operations. They share the lower operands, GMP and the proposed seed.
The checker links each seed to the preceding block and checks the prime
and prime-power counts separately. The extension checks every composite
increment and screens prime and prime-square terms. The complete test of
the additional H3 hypotheses on predecessor candidates still ends at
268.5 million.

```powershell
& $py "$dir/twin.py" pilot 4155 4161 $until
& $py "$dir/twin.py" extend 5370 10740 $until
& $py "$dir/twin_records.py" --pilot
```

The second command gives an upper limit of 10740 blocks. It checks
the deadline at block boundaries and may stop earlier. It resumes on
relaunch. The marker `.local/a211384-dec16/pause-twin` requests a stop.
Use `--match` with the archived endpoint in blocks to compare local
results with the tracked files. The archive ends at the last fully
checked block. A successful pilot alone gives no additional coverage.

### Arithmetic archives after the paired extension

Use the endpoint in units of 100000 from the last line of `twin.csv`.
The paired collection starts from the first unprocessed block and only
appends complete matches. During the original work sparse collection
started on resumption at block 6076. Fresh replays also collect earlier
residues. The upper-bound script filters to the subranges covered on
both runs. Keep the mask tables through 200 million from the earlier
density checks. Supply an in-budget UTC cutoff to each command taking
`$until`. The following commands compare existing archives.

```powershell
$blocks = [int]((Import-Csv "$dir/twin.csv" | Select-Object -Last 1).end / 100000)
& $py "$dir/twin_records.py" --match $blocks
& $py "$dir/special_records.py" --match
& $py "$dir/binary_witness.py" $until
& $py "$dir/high_powers.py"
& $py "$dir/check_high_powers.py" --table
& $py "$dir/quartic.py"
& $py "$dir/check_quartic.py" --table
& $py "$dir/audit_quartic.py"
& $py "$dir/additional_orders.py" $until
& $py "$dir/check_additional.py" --table
& $py "$dir/lift_orders.py" 50000000 $until
& $py "$dir/orders467.py" $until
& $py "$dir/check_lift.py" --table
& $py "$dir/pairs101.py"
& $py "$dir/check_pairs101.py" --table
& $py "$dir/audit_pairs101.py" --table
```

For a new archive, first supply the desired complete block count to
`twin_records.py --write`. Replace `--match` with `--write` on
the special record exporter and append `--write` to the binary,
high powers, quartic, additional orders, lift orders, orders467 and pairs101 generation
commands and to `check_additional.py --table`. These switches create
missing files and check existing ones. The search limit on lift orders
is 50 million. During development the same output was generated by
`--pilot` using the live ledgers and checked with `check_lift.py --pilot`
before copying the CSV. The certificate checker uses only sufficient
exclusions. It does not require completeness of the search.

The default checks without cache files treat the archived term values,
flags and residues as numerical inputs. To audit the [growth estimate](ap-growth.md),
`ap_growth.py` independently checks the prime counts in the finite
range by a progression sieve and by a covering with verified witnesses.
The explicit theorem used above that range is a separate analytic input.

### Additional prime periods

Use the same scratch directory, paired record files and compiled
libraries as for the binary checks. The search writes a candidate
list and a ledger of completed blocks. The test and final check
accept separate UTC cutoffs.

```powershell
& $py "$dir/prime_periods.py" list 10000 $until
& $py "$dir/prime_periods.py" test 10000 $until
& $py "$dir/check_prime_periods.py" --match
& $py "$dir/check_prime_periods.py" --table $until
& $py "$dir/audit_special.py" $until
& $py "$dir/period_crt.py" --combined
& $py "$dir/audit_periods.py" $until
```

After a cutoff the test command resumes from
`.local/a211384-dec16/period-blocks.jsonl`. Use a fresh ledger
for a full replay. To make a first archive use `--write` in place of
`--match`. The CRT count includes the earlier checks by
`check_orders.py`, the three binary witnesses and, in combined
mode, the mixed-family tests. [audit_special.py](audit_special.py) uses
the same replay to compare 25 distinct values in 18 blocks against
`special.json`, `binary.json` and `smooth-upper.json`, including both
pure-power terms used for the gcds. See [prime periods](prime-periods.md).

### Earlier prime-power witnesses

After the original and extended runs, [audit_early.py](audit_early.py)
links the 962 earlier gcd witnesses to the cached computations. It
recomputes 717 gcds directly from terms in the first 500 blocks and
checks the other 245 against the corresponding entries in the
extension ledger after matching its block hashes to the original scan.
The latter comparison still relies on the stored gcds.

```powershell
& $py "$dir/audit_early.py" $until
```

### Tests with few distinct odd primes

The short check `check_covers.py` computes the one-prime lower
bound, the squarefree test graph on seven odd primes and exact
conditional probabilities for several small examples. For the
[larger bands](covers.md#finite-measurements), use the first 500
original binary blocks and their flags with a fresh UTC deadline.

```powershell
& $py "$dir/cover_blocks.py" $until
```

Each row gives the lower and upper endpoints, prime count, pair count,
number with 3 dividing the term at the product, edge count and three
integer sums scaled by one million and rounded down.

## Skipped intervals, power periods and further mixed rows

Use the same PowerShell setup, work directory and compiler as the
paired scan. The long checks require its earlier local ledgers,
authenticated operand blocks and packed data, including the flags
for the order search. Supply a fresh UTC cutoff in `$until` for
each lengthy pass. Use the memory and GPU checks before starting
each job. Plan for the 25.48 GiB read-only prefix if not already
resident, plus about 14 GiB for a single trajectory pair. Run
sequentially when reproducing on a machine with limited headroom.

```powershell
foreach ($src in 'wide','auditstream','binary_filter','cascade') {
    $flags = if ($src -eq 'auditstream') {'-DSEGMENTED'} else {'-DDIRECT_LIMBS'}
    $dll = if ($src -in 'wide','auditstream') {"${src}2148"} else {$src}
    clang $flags -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/$dll.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $src" }
}
.\lab.cmd GPU -PlannedGiB 5
& $py "$dir/binary_bounds.py" $until
& $py "$dir/binary_filter.py" sieve 38830 10740 21475 $until
& $py "$dir/cascade.py" check 10740 $until
& $py "$dir/binary_bridge.py" bridge $until
& $py "$dir/bridge_records.py" bridge --match
& $py "$dir/binary_filter.py" sieve 37810 10740 20410 $until
& $py "$dir/binary_bridge.py" fifth $until
& $py "$dir/bridge_records.py" fifth --match
& $py "$dir/binary_filter.py" sieve 34590 10740 16755 $until
& $py "$dir/cascade.py" mixed59 10740 $until
& $py "$dir/binary_bridge.py" mixed59 $until
& $py "$dir/bridge_records.py" mixed59 --match
& $py "$dir/binary_terms.py" reset59 $until
& $py "$dir/reset59.py" match
& $py "$dir/reset59.py" replay $until
```

The CUDA scripts use the repository's local driver wrapper from
`oeis-a256174-boomerang-fractions` and NVIDIA's runtime compiler.
The [interval proof](bridges.md) describes both bound algorithms and
the checks. For discovery only, the pilot in binary_terms.py
recovers exact LCMs at selected high upper bounds. The paired
simulations and their upper-bound checks do not use those estimates.

For a CPU-only check of the supplied new witnesses use the following
after regenerating the earlier inputs. The first command resumes from
the completed blocks in `check-period-bank.jsonl`. Start in a fresh
scratch directory with the earlier data to repeat the full replay.

```powershell
& $py "$dir/check_period_bank.py" $until
& $py "$dir/check_progressions.py" table
& $py "$dir/check_density_bank.py"
```

To regenerate the candidates on an available CUDA device, use the
following commands. They operate on immutable input tables. The
`write` step below checks the scratch result before comparing
against the existing archive. Restart an interrupted mixed search
from its last completed stage.

```powershell
.\lab.cmd GPU -PlannedGiB 2
& $py "$dir/order_scan.py" $until
& $py "$dir/order_scan.py" $until --extra
& $py "$dir/bridge_periods.py" $until
& $py "$dir/period_bank.py" --match
& $py "$dir/progression_search.py" screen $until
& $py "$dir/progression_search.py" test $until
& $py "$dir/check_progressions.py" write
```

See [periods](period-bank.md) and [smooth counts](smooth-count.md)
for the arithmetic and the distinct scopes of the checks.

## Continuous extension and further 101-smooth cases

Use the 2148 DLLs from the preceding section and the same immutable
input ledgers and operand blocks. The new paired scan resumes from
the last complete direct and reverse record. The pilot checks the
last three blocks of the previous run. As before, give each long
operation enough time with a fresh UTC cutoff in `$until`.
The extension can run in several sessions. Repeat `extend` with a
fresh cutoff until the endpoint is reached. The `--long` option
uses the same long residue filter on CPU. The unscreened pilot and
the early part of the original run used the previous library.
For `match`, use the complete set of 21,475 blocks.

```powershell
$n = 21475
.\lab.cmd Memory -PlannedGiB 46
.\lab.cmd GPU -PlannedGiB 1
clang -DSEGMENTED -DLONG_SCREEN -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/auditstream.c" -o "$w/auditstream40960.dll" -L "$t/lib" -lgmp -fuse-ld=lld
if ($LASTEXITCODE -ne 0) { throw 'Build failed for the long screen' }
& $py "$dir/prime_screen.py"
& $py "$dir/continuation.py" pilot 10740 $until
& $py "$dir/continuation.py" extend $n $until --gpu
& $py "$dir/continuation.py" match $n
& $py "$dir/replay101.py" $until --last
& $py "$dir/replay101.py" $until --block 15090
& $py "$dir/replay101.py" $until --block 15225
& $py "$dir/replay101.py" $until --block 15252
& $py "$dir/replay101.py" $until --block 16747
& $py "$dir/archive_summary.py" $n
& $py "$dir/extended_bounds.py" $n
& $py "$dir/binary_bridge.py" pair101 $until
& $py "$dir/bridge_records.py" pair101 --match
& $py "$dir/replay101.py" $until
& $py "$dir/replay101.py" $until --pair
& $py "$dir/tails101.py" match
& $py "$dir/extra101.py" collect $until
& $py "$dir/extra101.py" match
& $py "$dir/check_tails101.py" table
& $py "$dir/tails101_orders.py" $until
& $py "$dir/check_tails101_orders.py" write
& $py "$dir/check_tails101_orders.py" second
& $py "$dir/more101.py"
& $py "$dir/check_more101.py" write
& $py "$dir/audit_more101.py"
& $py "$dir/safe101.py" write $until
& $py "$dir/safe101.py" table $until
```

The two [Python integer replays](replay101.py) reproduce the blocks
containing the selected terms at 1,223,853,461 and 2,095,071,179.
They use the earlier block seeds and the same authenticated operands.
The paired interval starting just above 2,073,100,000 uses the
endpoint from the fifth-power interval. The other two skipped
intervals do not provide seeds for this interval. The extended
scan is needed through at least 1,130,000,000 for the extra operands.
See the [classification](tail101-results.md), [exponent count](smooth101.md)
and [interval proof](bridges.md) for which checks depend on those terms.

## Improved effective growth

No earlier recurrence cache is needed for the following checks.
For the [finite prime counts](ap-union.md), use the two table
modes successively. The `cpu` and `check` commands recompute the
witnesses behind the four stored ledgers. The first two longer
Python commands in each loop need only the standard repository
environment. The separate GMP check requires the same local Lean
compiler and library as the paired scans.

```powershell
.\lab.cmd Memory -PlannedGiB 1
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/ap_bounds.py"
clang -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/ap_orders.c" -o "$w/ap_orders.dll" -L "$t/lib" -lgmp -fuse-ld=lld
if ($LASTEXITCODE) { throw "Build failed for ap_orders.c" }
foreach ($wide in $false,$true) {
    $opt = @()
    if ($wide) { $opt += '--wide' }
    & $py "$dir/ap_small.py" cpu $until @opt
    & $py "$dir/ap_large.py" check $until @opt
    & $py "$dir/check_ap_large.py" check $until @opt
}
```

The `gpu` mode of [ap_small.py](ap_small.py) generates a scratch
ledger with the local CUDA driver wrapper. Its `write` mode compares
that ledger with CPU sieving. Use `resume` on [ap_large.py](ap_large.py)
to produce scratch results with checkpoints after each interval, then
`write` on [check_ap_large.py](check_ap_large.py) to verify and compare
them. Keep the mode, UTC cutoff, optional `--wide` order in all cases.
To compare the external constants, pass the local path of the
[authors' text table](https://nt.math.ubc.ca/BeMaObRe/c-psi-theta-pi/c_all_rounded.txt)
as the only argument to [ap_bounds.py](ap_bounds.py). This checks the
specific file hash used for the calculations.

The earlier intermediate estimates can be checked separately by
running [ap_union.py](ap_union.py) without arguments and
[ap_middle.py](ap_middle.py) with a fresh UTC cutoff. The two
stronger estimates use the four ledgers just described.

## Growth from the running maximum

Use the same local paths and CPU limits as above. The [proof](ap-record.md)
uses the higher threshold. Checking the ledgers alone only verifies
the interval structure, counts and digests shown in the summary.
Fetch the [BMOR table](https://nt.math.ubc.ca/BeMaObRe/c-psi-theta-pi/c_all_rounded.txt)
as data if checking the external constant against the authors' file.
The constants command checks its SHA-256.

```powershell
$w = '.local/a211384-dec16'
$t = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH = "$t/bin;$env:PATH"
.\lab.cmd Memory -PlannedGiB 2
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/check_record.py" constants "$w/c_all_rounded.txt" --higher
& $py "$dir/check_record.py" ledger --higher
clang -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/ap_proth.c" -o "$w/ap_proth.dll" -L "$t/lib" -lgmp -fuse-ld=lld
if ($LASTEXITCODE) { throw "Build failed for ap_proth.c" }
$until = [datetime]::UtcNow.AddHours(4).ToString('yyyy-MM-ddTHH:mm:ssZ')
& $py "$dir/ap_small.py" cpu $until --higher
& $py "$dir/ap_record.py" resume $until --higher
& $py "$dir/check_record.py" check $until --higher
& $py "$dir/sample_record.py" $until
```

Use an appropriate UTC cutoff for each job. The small search uses
`gpu` followed by `write` to generate a scratch ledger and compare
it with the prime sieve. The large search uses the CUDA filter in
`resume` mode. Its `cpu` alternative uses GMP. The checker reads
the resulting local lists and verifies all the witnesses again.
The original computation ran `check_record.py stage $until $stop --higher`
with successive stops 1800, 2950 and 3243, resuming at the last
complete row after an interruption. Each stage compares digests of
all earlier lists to the scratch ledger before processing the new ones.
The full `check` mode ignores the scratch ledger.

To reproduce the intermediate multiplier 90721 instead, use
`--record` for `ap_small.py` and omit `--higher` on the other
two scripts. This uses 46631 primes per long interval. The
[short](ap-small-record.csv) and [long](ap-record.csv) ledgers
refer to this earlier calculation. From the pivot at \(10^{21}\)
through \(10^{96}\), the higher search can reuse those prime lists
when present, checking the stronger conditions on every witness.

## The 101 families and their first exponents

After the earlier 101 checks, use the new stored operands to check
the [progressions and cutoff](tail101-results.md). The first three
commands below need only the campaign files and local Python environment.

```powershell
.\lab.cmd Memory -PlannedGiB 3
.\lab.cmd GPU
$until = [datetime]::UtcNow.AddMinutes(20).ToString('yyyy-MM-ddTHH:mm:ssZ')
& $py "$dir/eleven101.py" check
& $py "$dir/check_front.py" check
& $py "$dir/front_limit.py" full $until
```

With the 50-million base cache, paired continuation through at least
14110 blocks and the 3000 libraries described below, regenerate the
operands and the searches as follows. Use a fresh cutoff if needed.
The first and second scans use accelerator controls on the initial and
final test ranges. All accepted congruences are checked again on CPU.
The CPU-only prime sieve above checks for missing factors independently.

```powershell
.\lab.cmd Memory -PlannedGiB 43
.\lab.cmd GPU -PlannedGiB 1
$until = [datetime]::UtcNow.AddHours(1).ToString('yyyy-MM-ddTHH:mm:ssZ')
& $py "$dir/eleven101.py" match $until
& $py "$dir/tail_front.py" early $until
& $py "$dir/tail_front.py" deep $until
& $py "$dir/front_terms.py" terms $until
& $py "$dir/front_terms.py" search
& $py "$dir/tail_front.py" rest $until
& $py "$dir/front_terms.py" more $until
& $py "$dir/front_terms.py" combined
& $py "$dir/check_front.py" write
& $py "$dir/tail_front.py" tip $until
& $py "$dir/front_terms.py" tip $until
& $py "$dir/front_limit.py" write
& $py "$dir/front_limit.py" full $until
```

The `write` modes compare existing certificates, creating only missing
ones. For the new witnesses `check_front.py table` repeats the small
block checks directly with offsets and hashes. The larger operands use
the earlier term files, [eleven101.json](eleven101.json) and the new
[initial](front-terms.json), [additional](front-rest.json) and
[last](front-tip.json) reconstructions. Each regenerated operand was
taken from a block matching the archived SHA-256.

## The two isolated multiples of 101

Use the complete continuation, the earlier bridge records and the same
scratch directory `$w`. A short archive check reads the stored term
values and summaries. It does not reconstruct the operands, sieve the
skipped indices or repeat the steps of the two recurrences.

```powershell
& $py "$dir/singleton_records.py" check 1 40900 24698
& $py "$dir/singleton_records.py" check 2 43500 28539
& $py "$dir/check_singletons.py"
```

For a full replay, keep the 2148 libraries in place. Build the
larger libraries with the same Lean Clang and GMP setup. Run the
following phases serially. Check available memory and device load
between stages. The `gpu` step uses the device for the initial
upper bounds. Both refinement orders run on CPU. Each `recover`
run can take hours and restarts from the last completed block.
Use a fresh, authorized absolute UTC cutoff in `$until` for each
long step. If a time or memory check interrupts a step, inspect
the last completed record and rerun that command with the new
cutoff after checking resources. The `match` step requires a
complete run in scratch.

```powershell
$t = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH = "$t/bin;$env:PATH"
$w = '.local/a211384-dec16'
foreach ($src in 'wide','auditstream','binary_filter','cascade') {
    $flags = if ($src -eq 'auditstream') {'-DSEGMENTED'} else {'-DDIRECT_LIMBS'}
    clang $flags -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/${src}3000.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $src" }
}
.\lab.cmd Memory -PlannedGiB 46
.\lab.cmd GPU -PlannedGiB 7
& $py "$dir/singleton_bounds.py" gpu 1 $until
& $py "$dir/singleton_bounds.py" refine 1 40900 21475 $until
& $py "$dir/singleton_bridge.py" collect 1 $until 2477505030
& $py "$dir/singleton_bridge.py" bounds 1 40900 24698
& $py "$dir/singleton_bridge.py" recover 1 40900 24698 $until
& $py "$dir/singleton_records.py" match 1 40900 24698
```

The second reconstruction uses the upper bound on the term at
2,494,800,000 from the first reconstruction. Each stage reads
the block lengths through half its own endpoint. The coarse
sieve digest and the two refinement orders must agree before
using their estimates.

```powershell
$origin = 24948
foreach ($end in 26114,27400,28400,28800,29164) {
    .\lab.cmd Memory -PlannedGiB 46
    .\lab.cmd GPU -PlannedGiB 7
    & $py "$dir/singleton_bounds.py" gpu $end $until
    if ($LASTEXITCODE -ne 0) { throw "Check sieve at $end" }
    & $py "$dir/singleton_bounds.py" refine $end 43500 $origin $until
    if ($LASTEXITCODE -ne 0) { throw "Check refinement at $end" }
    $origin = $end
}
& $py "$dir/singleton_bridge.py" collect 2 $until 2862219360 2853991140
& $py "$dir/singleton_bridge.py" bounds 2 43500 28539
& $py "$dir/singleton_bridge.py" recover 2 43500 28539 $until
& $py "$dir/singleton_records.py" match 2 43500 28539
```

## Larger divisor thresholds

For the larger cutoff calculation use the same work directory and
the archived binary range. The `outer` search uses the remaining
unsigned 32-bit range. The Python replay needs the raw endpoint of
the preceding block. The `full` check reads the campaign files alone,
tests the arithmetic and sieves all primes through \(2^{32}-1\).
It takes several minutes. Use `check` to omit the final sieve.

```powershell
.\lab.cmd Memory -PlannedGiB 43
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/tail_front.py" outer $until
& $py "$dir/replay101.py" $until --outer
& $py "$dir/outer_limit.py" full $until
```

## Reconstructing the shared divisor and checking its progressions

Use the earlier `binary-coarse.json` in scratch and the completed
14,582-block scan. Run both refinements before the recovery. The
bounds check compares every retained list. Use a fresh cutoff
for hours-long commands as needed.

```powershell
.\lab.cmd Memory -PlannedGiB 44
.\lab.cmd GPU
& $py "$dir/binary_filter.py" sieve 32500 14582 15270 $until
& $py "$dir/cascade.py" outer 14582 $until
& $py "$dir/outer_bridge.py" bounds 15213
& $py "$dir/outer_bridge.py" recover 15213 $until
& $py "$dir/outer_bridge.py" match 15213
& $py "$dir/replay101.py" $until --shared
```

The short arithmetic checks use the saved terms and summaries.
The `all` command recomputes the intermediate linear bound after
49 further witnesses in this one family. The preceding section's
`full` check also uses the shared divisor record.

```powershell
.\lab.cmd Memory -PlannedGiB 4
& $py "$dir/outer_bridge.py" check 15213
& $py "$dir/outer_limit.py" check
& $py "$dir/outer_orders.py" check
& $py "$dir/outer_orders.py" all
```

## The final 101-smooth table

Run after the earlier positive witness checks. The first command
regenerates the extra table from the first ten cached blocks and
the indicated larger terms. The second works without the cache.
It checks every extra progression, the 106 remaining small cases
and the two computations of each upper fraction. Allow several
minutes and give each command a fresh UTC cutoff.

```powershell
.\lab.cmd Memory -PlannedGiB 6
.\lab.cmd GPU
& $py "$dir/million_orders.py" search $until
& $py "$dir/million_orders.py" check $until
```

The expected count is 80,163 additions to 15,235 previous
progressions. The 13 rows contribute at most 0.393976853 to the
linear coefficient. Combining with the earlier 97-smooth result
gives 0.621888575 outside the two-variable family.

## Extended divisor lists

After the two earlier prime-product checks, verify the 62 remaining
lists through \(101^5-1\). The first command checks the two factors,
divisor arithmetic and total count of primes. The second repeats
the full sieve and product test in four contiguous intervals. On
the 16-logical-processor machine run the latter alone with a mask
of 15 covering the entire pool.

```powershell
.\lab.cmd Memory -PlannedGiB 4
.\lab.cmd GPU
& $py "$dir/next_limit.py" check
(Get-Process -Id $PID).ProcessorAffinity = 15
& $py "$dir/next_limit.py" $until
```

For the additional Python replay of the maximal index divisors
of the two isolated cases, keep the 500 base blocks and the
packed extended blocks in place. This checks 100 small values
against the authenticated base blocks, decodes each required
previous block and rebuilds blocks 577, 601 and 702 by segmented
factorization and exact Python arithmetic.

```powershell
.\lab.cmd Memory -PlannedGiB 40
.\lab.cmd GPU
& $py "$dir/replay_operands.py" $until
```

## Exponent pairs modulo 2520

Keep the 500 authenticated blocks, the four larger divisor terms
and the earlier witness tables in place. Use a fresh absolute UTC
cutoff for each timed command. The GPU search checks a CPU sample
before and during the run. The table check is CPU only and does
the full calculation from the positive witnesses.

~~~powershell
.\lab.cmd Memory -PlannedGiB 5
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/orbit101.py" find $until
& $py "$dir/large_orbits.py" $until
& $py "$dir/check_orbits.py" table $until
& $py "$dir/orbit101.py" full $until
& $py "$dir/cutoff_prime.py" check
~~~

Both counts give 73,360,128 and 1,949,168 per billion.
The last command verifies the core factorization and the
49-digit prime certificate with standard Python integers.
Use the search mode with a UTC cutoff to repeat discovery.
The independent checker for the earlier ten core tests remains
a prerequisite.

## The two shared index divisors

Start with the earlier singleton and bridge ledgers, including
coarse bounds at blocks 24948, 26114 and 27400. The partial pass
reads the coarse SHA-256 commitments and refines each block in
both orders. Use the previously built 3000 DLLs. Run from the
project root with the same working directory and Python environment.
Allow time for each recovery and renew the UTC cutoff as needed.
The ledgers resume after the last complete block.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/singleton_bounds.py" partial 24948 39700 21475 23934 $until
& $py "$dir/shared101.py" bounds 23 23448
& $py "$dir/shared101.py" recover 23 23448 $until
& $py "$dir/shared101.py" write 23 23448
& $py "$dir/shared101.py" match 23 23448
& $py "$dir/shared101.py" check 23 23448
& $py "$dir/singleton_bounds.py" partial 26114 41700 24948 26114 $until
& $py "$dir/singleton_bounds.py" partial 27400 41700 26114 26139 $until
$ns = & $py -c "import json;print(*sorted(n for s in open('.local/a211384-dec16/partial-refine-26114-26114-41700.jsonl') for n,b in json.loads(s)['pairs'] if n<=2593500000 and b>=42010))"
$keys = $ns.Split(' ')
if ($keys.Count -ne 76) { throw 'changed peak list' }
& $py "$dir/singleton_bridge.py" probe 2 $until @keys
& $py "$dir/shared101.py" bounds 43 25935
& $py "$dir/shared101.py" recover 43 25935 $until
& $py "$dir/shared101.py" write 43 25935
& $py "$dir/shared101.py" match 43 25935
& $py "$dir/shared101.py" check 43 25935
~~~

The 76 exact moduli replace upper bounds only in the second sum.
Pilot probes used to choose the starting blocks are unnecessary
once those blocks are specified. The checks on the saved summaries
take the histograms and selected terms as numerical inputs.

## Growth and the four-exponent count

The growth checker uses only Python integers and fractions.
For the 997-smooth calculation first check the two earlier divisor
lists and provide the authenticated first 500 blocks. Use the CPU
table mode for the exact count. The GPU mode checks the arithmetic
with a separate congruence evaluation and upward rounding.

~~~powershell
& $py "$dir/upper_growth.py"
& $py "$dir/upper_prefix.py"
.\lab.cmd Memory -PlannedGiB 5
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/quartic60.py" $until
& $py "$dir/check_quartic60.py" table $until
& $py "$dir/check_quartic60.py" gpu $until
~~~

The last two runs give 555366 and 385659 per billion. The per-case
SHA-256 is 5a62580533bc8842ba50da39e2d877f93af308b80cce461be41b71a814936caf.

## The one-variable extensions and adjacent blocks

After the earlier million-term table and the two shared terms,
run the following commands. Table mode verifies every new witness
against cached operands. It does both counts. Check mode accepts
the gcd inputs as premises. The final count is 169,826 progressions
and the two resulting linear coefficients are 0.386159488 and
0.614071210.

~~~powershell
.\lab.cmd Memory -PlannedGiB 6
.\lab.cmd GPU
& $py "$dir/longer_orders.py" search 23 $until
& $py "$dir/longer_orders.py" search 43 $until
& $py "$dir/longer_orders.py" table 43 $until
& $py "$dir/recovered_limit.py" 0
~~~

The adjacent intervals continue from the exact final terms of the
first singleton and the pair at \(59^3\cdot101^2\). Keep the local
ledgers for those two calculations. Supply a fresh deadline to each
recovery. The first argument after the mode selects the interval.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU
& $py "$dir/adjacent101.py" seed 2510
& $py "$dir/adjacent101.py" recover 2510 $until
& $py "$dir/adjacent101.py" write 2510
& $py "$dir/adjacent101.py" match 2510
& $py "$dir/adjacent101.py" check 2510
& $py "$dir/adjacent101.py" seed 2124
& $py "$dir/adjacent101.py" recover 2124 $until
& $py "$dir/adjacent101.py" write 2124
& $py "$dir/adjacent101.py" match 2124
& $py "$dir/adjacent101.py" check 2124
& $py "$dir/recovered_limit.py"
& $py "$dir/check_ranges.py" --current
~~~

For a separate replay of the final 100,000 steps at each target,
use the following commands one at a time. They require the matching
preceding block, the seed ledger and the earlier cofactor data.
The arithmetic and factorization for these four blocks use Python
integers.

~~~powershell
& $py "$dir/replay101.py" $until 23
& $py "$dir/replay101.py" $until 43
& $py "$dir/replay101.py" $until 2510
& $py "$dir/replay101.py" $until 2124
~~~

## Predecessor prime at 2,322,682,889

Reuse the partial refinement for the term with key 23. For this
earlier target all 20 large bounds can use the first singleton
operand table. Key 43 above required the larger probe table.
Run each high-memory job alone, with fresh checks and a UTC deadline.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU
$ns = & $py -c "import json;print(*sorted(n for s in open('.local/a211384-dec16/partial-refine-24948-23934-39700.jsonl') for n,b in json.loads(s)['pairs'] if n<=2290700000 and b>=40050))"
$keys = $ns.Split(' ')
if ($keys.Count -ne 20) { throw 'changed peak list' }
& $py "$dir/singleton_bridge.py" collect 1 $until @keys
& $py "$dir/shared101.py" bounds 2322 22907
& $py "$dir/shared101.py" recover 2322 22907 $until
& $py "$dir/shared101.py" write 2322 22907
& $py "$dir/shared101.py" match 2322 22907
& $py "$dir/shared101.py" check 2322 22907
& $py "$dir/replay101.py" $until 2322
& $py "$dir/check_ranges.py" --current --prime
~~~

At the earlier 15,089-block prefix the final command independently
recounted primes in nine separated ranges, also comparing the paired
digests and gap summaries. That prefix through 1,508,900,000 and
those ranges together covered
1,692,389,922 distinct composite indices.

## Extended divisor sieve

Run after the complete earlier 32-bit prime sieve and the shared
and adjacent reconstructions. The GPU run resumes a local ledger.
CPU mode recomputes every segment even if the ledger is present.
The two modes use the same product-gcd arithmetic. Check mode
validates the ledger and compares the prime counts. The last two
commands use the stored factors and terms directly. Their
completeness relies on the corresponding sieve runs.

~~~powershell
.\lab.cmd Memory -PlannedGiB 5
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/long_sieve.py" gpu $until
& $py "$dir/long_sieve.py" cpu $until
& $py "$dir/long_sieve.py" check
& $py "$dir/recovered_limit.py" 3
& $py "$dir/recovered_limit.py" 3 extended
~~~

Expect 242 maximal pairs and five successful cases.
See [the two sieve bands and the remaining cutoffs](tail101-results.md#all-108-cases-after-reconstruction).

## Next predecessor probe

The prime 2,956,198,547 divides \(667\cdot101^{51}-1\).
The initial GPU pilot matched all six control blocks but projected
a loss on 398 blocks including startup. The CPU sweep reads
the same bit lengths. Use the saved continuation, earlier singleton
ledger and the 3000 libraries. The 398-block pass ends at 2,956,200,000.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU -PlannedGiB 7
& $py "$dir/singleton_bounds.py" gpu 29562 $until
& $py "$dir/singleton_bounds.py" cpu 29562 $until
& $py "$dir/singleton_bounds.py" partial 29562 44300 29164 29562 $until
$ns = & $py -c "import json;print(*sorted(n for s in open('.local/a211384-dec16/partial-refine-29562-29562-44300.jsonl') for n,b in json.loads(s)['pairs'] if b>=44700))"
$keys = $ns.Split(' ')
if ($keys.Count -ne 10) { throw 'changed peak list' }
& $py "$dir/singleton_bridge.py" probe 2 $until @keys
foreach ($i in 29516,29525,29539) {
    & $py "$dir/shared101.py" bounds 2956 $i
}
~~~

The two refinement orders retained 2,585 candidates. The ten
largest estimates at or above 44,700 gave the following exact
modulus lengths from the authenticated cofactor blocks.

| Index | Bits |
| ---: | ---: |
| 2,945,039,370 | 44,336 |
| 2,949,569,700 | 44,437 |
| 2,949,795,030 | 44,447 |
| 2,950,130,190 | 44,357 |
| 2,950,373,580 | 44,506 |
| 2,951,690,280 | 44,466 |
| 2,952,584,250 | 44,495 |
| 2,953,840,890 | 44,286 |
| 2,953,900,950 | 44,341 |
| 2,953,928,670 | 44,537 |

The upper seeds for the three starts have 44,687, 44,687 and
44,699 bits respectively. The exact moduli at the proposed
mergers fail the sufficient comparison. There is no conclusion
about whether the two trajectories would later meet.
No blocks from this probe are included in the verified ranges.

## From 2,916,400,000 to the next two tests

The first continuation uses the two original 3000 libraries. Start
with the completed singleton-2 ledger and a continuous prefix of
at least 15,089 blocks. The second continuation uses a separate
build to lift the old 30,000-block limit to 30,178. The direct
sieve stores least factors up to the square root in unsigned
16-bit cells. The reverse segment uses primes through 54,983,
whose square is 3,023,130,289. All loop values, including the
last step past the endpoint, are less than \(2^{32}\).
At most nine distinct factors occur since the first ten primes
have product 6,469,693,230. The cache needs only the primes
through 59 since the next prime 61
gives \(\lfloor30177/61\rfloor<500\). This bound applies to
all recursive dependencies. Each native pass checks the output
capacity. These changes apply to direct recovery only. The earlier
coarse and refined upper estimates keep their own bounds.

Run from the root with the same processor mask and thread settings
as above. Set a fresh UTC cutoff in $until for each long command.
Run heavy commands serially. Check the two headroom counters again
before each recovery or replay. Use the project Python as $py and
the campaign folder as $dir.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU
& $py "$dir/adjacent101.py" seed 2956
& $py "$dir/adjacent101.py" recover 2956 $until
foreach ($mode in 'write','match','check') {
    & $py "$dir/adjacent101.py" $mode 2956
    if ($LASTEXITCODE) { throw $mode }
}
& $py "$dir/check_ranges.py" --current --prime 2956
& $py "$dir/recovered_limit.py" 4 extended
& $py "$dir/replay101.py" $until 2956
~~~

Use the same 4.36.0 toolchain as for the 3000 libraries.

~~~powershell
$t = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH = "$t/bin;$env:PATH"
$w = '.local/a211384-dec16'
foreach ($src in 'wide','auditstream') {
    $flags = if ($src -eq 'auditstream') {'-DSEGMENTED'} else {'-DDIRECT_LIMBS'}
    clang $flags -DWIDE_BLOCKS=30178 -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/${src}30178.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $src" }
    Get-FileHash "$w/${src}30178.dll" | Select-Object -ExpandProperty Hash
}
~~~

The larger library names are selected only for recoveries with an
endpoint above 30,000 blocks. The last-block Python replay factors
the target interval independently, and needs the native factor
table only for the earlier operands.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU
& $py "$dir/adjacent101.py" seed 3017
& $py "$dir/adjacent101.py" recover 3017 $until
foreach ($mode in 'write','match','check') {
    & $py "$dir/adjacent101.py" $mode 3017
    if ($LASTEXITCODE) { throw $mode }
}
& $py "$dir/check_ranges.py" --current --prime 3017
& $py "$dir/recovered_limit.py" 5 extended
& $py "$dir/replay101.py" $until 3017
~~~

The command to check the separate [divisor obstruction](predecessor-pairs.md)
and two trial-division examples is

~~~powershell
& $py "$dir/check_predecessor_pairs.py"
~~~

## Extra exponent progressions

Use the project Python with assertions enabled and the same CPU
affinity as above. Set `$until` to a fresh absolute UTC deadline.
The proof of the count is in [joint-periods.md](joint-periods.md).
Use the stored CSV files directly to verify positive results. The
checks need the first 50 million terms in the authenticated cache,
the earlier exponent witnesses and the paired results through 3017.

~~~powershell
.\lab.cmd Memory -PlannedGiB 5
.\lab.cmd GPU
& $py "$dir/check14243.py" measure $until
& $py "$dir/followup_count.py" check $until
& $py "$dir/followup_count.py" measure $until
& $py "$dir/joint_bound.py" test
& $py "$dir/joint_bound.py" measure $until 20000 1000000
& $py "$dir/joint_bound.py" measure $until 50000 5000000
~~~

The measure commands include the witness checks. The separate check
of the 79 progressions also authenticates earlier front operands.
The optional GPU discovery used the local NVRTC backend. The first
command below needs a new scratch ledger, so skip it when the
completed ledger is present. The CSV writers compare existing files.

~~~powershell
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/more14243.py" 500 5000000 $until
& $py "$dir/check14243.py" write $until
& $py "$dir/mixed_tail.py" 20000 1000000 $until
& $py "$dir/mixed_tail.py" 50000 5000000 $until
~~~

For [the four mixed 97-smooth rows](joint-periods.md#four-further-families)
run the following. The first command is optional GPU discovery.
The second checks the positive witnesses and the count on the CPU.

~~~powershell
& $py "$dir/joint97.py" find 50000 5000000 $until
& $py "$dir/joint97.py" measure 50000 5000000 $until
~~~

Run the second check across both lists, reading the local blocks
through 50 million. The measure mode skips those reads.

~~~powershell
& $py "$dir/audit_joint.py" full $until
~~~

## Early exponent cutoffs below 101

The first part uses only candidate generation on GPU. The full
command checks divisibility against a segmented CPU sieve through
\(2^{32}-1\). The next two commands compare sorted prime digests
and hits in each band up to \(59^6-1\). They resume completed
segments in the scratch ledgers long97.gpu and long97.cpu.
Use new ledgers for a complete repetition. The check command
compares both completed ledgers.

~~~powershell
.\lab.cmd Memory -PlannedGiB 4
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/cutoff97.py" find $until
& $py "$dir/cutoff97.py" full $until
& $py "$dir/long97.py" gpu $until
& $py "$dir/long97.py" cpu $until
& $py "$dir/long97.py" check $until
& $py "$dir/cutoff97.py" small $until
& $py "$dir/check_cutoff97.py" pilot $until
& $py "$dir/cutoff97_terms.py" plan $until
~~~

To extend the saved block at 3,017,800,000, use the same build
loop as for 30178 with **30243** in the macro and both library
names. Keep the earlier builds. The square root of the new endpoint
has integer part 54,993. The prime table through 55,100 suffices,
and the next block dependency at 61 still lies within the raw cache.
The final block needs the continuous prefix through block 15122.
To reproduce all 62 earlier operands, use the saved prefix through
block 16500, the two existing isolated ledgers and the base cache.
Use one heavy worker at a time.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU
& $py "$dir/adjacent101.py" seed 3024
& $py "$dir/adjacent101.py" recover 3024 $until
foreach ($mode in 'write','match','check') {
    & $py "$dir/adjacent101.py" $mode 3024
    if ($LASTEXITCODE) { throw $mode }
}
& $py "$dir/check_ranges.py" --current --prime 3024
& $py "$dir/replay101.py" $until 3024
& $py "$dir/cutoff97_terms.py" write $until
& $py "$dir/cutoff97_terms.py" match $until
foreach ($job in 2514,2515) {
    & $py "$dir/adjacent101.py" seed $job
    if ($LASTEXITCODE) { throw $job }
    & $py "$dir/adjacent101.py" recover $job $until
    if ($LASTEXITCODE) { throw $job }
    foreach ($mode in 'write','match','check') {
        & $py "$dir/adjacent101.py" $mode $job
        if ($LASTEXITCODE) { throw $mode }
    }
    & $py "$dir/replay101.py" $until $job
    if ($LASTEXITCODE) { throw $job }
}
& $py "$dir/check_ranges.py" --current --prime all
& $py "$dir/check_cutoff97.py" write $until
& $py "$dir/check_cutoff97.py" table $until
& $py "$dir/check_cutoff97.py" check $until
& $py "$dir/audit_cutoffs.py"
& $py "$dir/period43.py"
& $py "$dir/joint97.py" updated 50000 5000000 $until
& $py "$dir/audit_joint.py" updated $until
~~~

## December 19 and 20 extensions

Use a fresh UTC cutoff in $until and the earlier prefix, bridge
ledgers and base cache. Run from the project root, with the four
logical processors and single-threaded library settings above.
Keep existing DLLs for replay of earlier stages. These builds cover
up to 3,586,500,000. The new sieve table reaches 60,000. At this
size every index divided by a prime at least 61 lies below 59 million.
Recheck the memory and GPU budgets between jobs. Use a single heavy
worker. Stop on any nonzero process exit.

~~~powershell
$t="$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH="$t/bin;$env:PATH"
$w='.local/a211384-dec16'
foreach ($src in 'wide','auditstream','binary_filter','cascade') {
    $flags = if ($src -eq 'auditstream') {'-DSEGMENTED'} else {'-DDIRECT_LIMBS'}
    clang $flags -DWIDE_BLOCKS=35865 -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/$($src)35865.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE) { throw "Build failed for $src" }
}
.\lab.cmd Memory -PlannedGiB 46
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/continuation.py" extend 21475 $until --gpu
foreach ($mode in 'append','match','check') {
    & $py "$dir/continuation.py" $mode 21475
    if ($LASTEXITCODE) { throw $mode }
}
.\lab.cmd GPU -PlannedGiB 8
& $py "$dir/singleton_bounds.py" gpu 35865 $until
.\lab.cmd Memory -PlannedGiB 40
& $py "$dir/singleton_bounds.py" refine 35865 47000 35850 $until
& $py "$dir/singleton_bounds.py" partial 35865 48000 30243 35850 $until
.\lab.cmd Memory -PlannedGiB 47
& $py "$dir/shared101.py" bounds 3574 35280
& $py "$dir/shared101.py" recover 3574 35280 $until
foreach ($mode in 'write','match','check') {
    & $py "$dir/shared101.py" $mode 3574 35280
    if ($LASTEXITCODE) { throw $mode }
}
foreach ($k in 3586,2348,2661) {
    .\lab.cmd Memory -PlannedGiB 47
    .\lab.cmd GPU -PlannedGiB 1
    & $py "$dir/adjacent101.py" seed $k
    if ($LASTEXITCODE) { throw $k }
    & $py "$dir/adjacent101.py" recover $k $until
    if ($LASTEXITCODE) { throw $k }
    foreach ($mode in 'write','match','check') {
        & $py "$dir/adjacent101.py" $mode $k
        if ($LASTEXITCODE) { throw $mode }
    }
}
& $py "$dir/recovered_limit.py" 7 extended
& $py "$dir/next_cutoffs.py" 4
& $py "$dir/audit_cutoffs.py" --extended
& $py "$dir/joint97.py" extended 50000 5000000 $until
& $py "$dir/audit_joint.py" extended $until
& $py "$dir/check_ranges.py" --latest
& $py "$dir/block_counts.py" $until --since-17033
foreach ($b in 18335,18507,19439,21475,17034,18000,18001,20432,21248,21351,21472,17933) {
    & $py "$dir/replay101.py" $until --block $b
    if ($LASTEXITCODE) { throw $b }
}
foreach ($k in 3574,3586,2348,2661) {
    & $py "$dir/replay101.py" $until $k
    if ($LASTEXITCODE) { throw $k }
}
~~~

The replay reconstructs selected blocks with Python integer arithmetic
and shared inputs. It checks serialization digests and selected terms.
For the two interval counts, compare the union with the union before
the extension from block 17033. The latest range checker only includes
new isolated intervals for which the corresponding JSON files exist.

## Pilot near 3209158922

The first command below uses the completed coarse GPU ledger through
block 35,865. It refines zero-based blocks 32,000 through 32,091
in both orders, keeping 97,824 of 1,103,335 candidates. Of these,
97,347 precede 3,209,158,922. The second command reconstructs
proper-divisor inputs to the three largest estimated moduli before
the target in this interval. With fresh time limits and one heavy
worker at a time, run from the project root.

~~~powershell
.\lab.cmd GPU -PlannedGiB 1
.\lab.cmd Memory -PlannedGiB 40
& $py "$dir/singleton_bounds.py" partial 35865 45600 32000 32092 $until
.\lab.cmd Memory -PlannedGiB 46
& $py "$dir/singleton_bridge.py" probe 2 $until 3207564360 3207298710 3209155950
~~~

| Index | Upper exponent | Exact modulus bit length |
| ---: | ---: | ---: |
| 3,207,564,360 | 47,130 | 46,906 |
| 3,207,298,710 | 47,080 | 46,758 |
| 3,209,155,950 | 47,072 | 46,796 |

For the rest of the interval after 3,024,300,000, replace 32000
by 30243 in the partial command, retaining 32092 as the upper end.
This continues the existing ledger toward earlier blocks. Inspect
its final complete row before restarting. These modulus checks alone
give no term at the target and add no composite jump checks.

## December 20 and 21 continuations

Use the PowerShell environment above with affinity 15 and single-thread
libraries. Set $until to the intended UTC cutoff. The historical run
used 2026-12-21T07:14:10Z for the long continuations. Use a later date
when reproducing. The local base cache, continuation ledger, paired
checkpoints and the four earlier library sizes remain necessary.
Compiled libraries and working ledgers stay under .local. Keep a
single heavy process active at a time. Check capacity again before
every launch and stop on any nonzero exit code.

The new cap is 38,635 blocks of 100,000. Its largest index plus
a prime stride is below 2^32. The largest required sieve factor
is at most 62,157 and the prime table ends at 62,191. No index has
ten different prime factors since the first ten primes multiply to
6,469,693,230. A cofactor with divisor prime at least 79 is below
50 million. The dependencies above the raw cache therefore include
73. The prefix ledger supplies the required half-endpoints. The
largest block executed here was 36,669.

~~~powershell
$t="$HOME/.elan/toolchains/leanprover--lean4---v4.36.0"
$env:PATH="$t/bin;$env:PATH"
$w='.local/a211384-dec16'
foreach ($src in 'wide','auditstream') {
    $flags = if ($src -eq 'auditstream') {'-DSEGMENTED'} else {'-DDIRECT_LIMBS'}
    clang $flags -DWIDE_BLOCKS=38635 -O3 -ffreestanding -isystem "$t/include/clang" -Wall -Wextra -shared "$dir/$src.c" -o "$w/$($src)38635.dll" -L "$t/lib" -lgmp -fuse-ld=lld
    if ($LASTEXITCODE) { throw "Build failed for $src" }
}
foreach ($k in 3209,3667,3263,2465,2473) {
    .\lab.cmd Memory -PlannedGiB 47
    .\lab.cmd GPU -PlannedGiB 1
    & $py "$dir/adjacent101.py" seed $k
    if ($LASTEXITCODE) { throw $k }
    & $py "$dir/adjacent101.py" recover $k $until
    if ($LASTEXITCODE) { throw $k }
    foreach ($mode in 'write','match','check') {
        & $py "$dir/adjacent101.py" $mode $k
        if ($LASTEXITCODE) { throw $mode }
    }
    & $py "$dir/replay101.py" $until $k
    if ($LASTEXITCODE) { throw $k }
}
& $py "$dir/check_ranges.py" --latest
& $py "$dir/next_cutoffs.py" 6
& $py "$dir/audit_cutoffs.py" --latest
~~~

The replay option `--range JOB BLOCK` following $until uses a
**one-based** block number. For example `--range 2465 24218`
checks the smallest new composite gap. These replays factor and
round in Python using the earlier seed and authenticated lower data.
The final job 2473 also checks its endpoint at 2,477,000,000
against the two original trajectories in singleton-1.

### Additional four-prime witnesses

Run the original high-powers and quartic checks first. The original
174 cases retain their case numbers. The search uses the same
old prefix and the completed 3209 archive. The independent replay
also needs 3667. Its supplementary check at 3,599,056,403 does
not add a witness.

~~~powershell
.\lab.cmd Memory -PlannedGiB 47
.\lab.cmd GPU -PlannedGiB 1
foreach ($mode in 'plan','run','write','check') {
    & $py "$dir/quartic_extend.py" $mode $until
    if ($LASTEXITCODE) { throw $mode }
}
.\lab.cmd Memory -PlannedGiB 47
.\lab.cmd GPU -PlannedGiB 1
foreach ($mode in 'sets','replay','gpu','table') {
    & $py "$dir/check_quartic_extra.py" $mode $until
    if ($LASTEXITCODE) { throw $mode }
}
~~~

The GPU and table modes gave a rounded upper coefficient of 77,648
per billion. The rounded per-case digest was
`c885e104b7e86886069765a00b0ca3aca3d8f556bcc4d6c845e1da873dcced4b`.

### Selected block replays

In addition to the five target replays above, the following 16 blocks
were checked with Python integers. The table uses one-based numbers.
All blocks matched. This is a sample of the 4,026 new blocks.

| Job | Target block | Additional blocks |
| ---: | ---: | --- |
| 2465 | 24,651 | 23,935, 24,218, 24,518 |
| 2473 | 24,730 | 24,652, 24,728, 24,770 |
| 3209 | 32,092 | 30,244, 30,252 |
| 3263 | 32,629 | 32,093, 32,283, 32,346 |
| 3667 | 36,669 | 35,866, 35,991, 36,500, 36,501, 36,650 |

The first, last and minimum-gap blocks are included for every job.
The last two jobs above include the 182-bit increase at block 32,283
and both sides of the dependency transition at block 36,501.
For the last four single-block replays the planned host allocation
was 45 GiB. They use a half-length sieve and release it before the
Python loop. The paired recovery uses the full-length sieve.

~~~powershell
.\lab.cmd Memory -PlannedGiB 45
.\lab.cmd GPU -PlannedGiB 1
& $py "$dir/replay101.py" $until --range 3667 36501
~~~
