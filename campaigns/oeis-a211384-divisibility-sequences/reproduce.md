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
& $py "$dir/check_obstruction.py"
& $py "$dir/exponents.py"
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
& $py "$dir/aggregate.py" --overlap
$env:A211384_UNTIL = [datetime]::UtcNow.AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ssZ')
& $py "$dir/check_tail.py"
Remove-Item Env:A211384_UNTIL
```

Check the exit status of each command. The baseline computes every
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
.\lab.cmd Verify oeis-a211384
```

Expect exit 0. The output is large because [Proof.lean](Proof.lean)
prints the actual theorems as well as their axioms. Inspect the matching
statements and all 92 axiom reports. The [local statement audit](lean-audit.md)
records the types and axiom groups for comparison. The run used only subsets of
`propext`, `Classical.choice` and `Quot.sound`. Small table evaluations,
including `Lowell.value625`, use kernel computation. Allow substantial
memory for this step. The root conjecture and H3 remain unproved.
`Lowell.h3_iff` verifies an equivalence. The names `PrimeScreen`,
`SquareScreen` and `LeastScreen` denote explicit finite assumptions.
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
