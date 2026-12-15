# The all-length check from 230 through 271

This calculation addresses individual \(B\) in the stated range. In particular it leaves the separate case 220 unchanged. The upper bound is given by [the construction](problem.md). For the lower bound, use the exact multiplier enclosure, moment tests and prime-power charges from [the first 200 cases](finite.md) and the extra pair bound \(2|d_2|<s\) from [the next range](range219.md). The midpoint and streaming tests have the same mathematical basis but different algorithms for generating integral words. Two residual cases need a further test of complete words.

## Inputs and coverage

The independent CPU sieve [cover_box.py](cover_box.py) regenerates all rows and compares them with [the cached GPU results](box-201-300.jsonl). Here is the distribution of the 2,112 survivors of that comparison. [range_checks.py](range_checks.py) checks that both charge implementations agree on the 1,415 remaining rows, including the non-core prices. All omitted \(B\) in this interval have zero candidates.

| \(B\) | After moments | After charges |
|---:|---:|---:|
| 230 | 1,928 | 1,325 |
| 231 | 13 | 12 |
| 234 | 19 | 7 |
| 236 | 1 | 0 |
| 237 | 2 | 0 |
| 245 | 11 | 1 |
| 246 | 5 | 1 |
| 252 | 40 | 30 |
| 253 | 1 | 0 |
| 254 | 1 | 0 |
| 258 | 7 | 3 |
| 259 | 20 | 12 |
| 260 | 28 | 19 |
| 264 | 26 | 5 |
| 265 | 6 | 0 |
| 266 | 4 | 0 |

Use the largest prime \(p\) of \(B(B+1)\) as the core. It occurs to the first power for every row that reaches this stage. In [Middle.cs](Middle.cs) a larger non-core power is permitted when its product with the core exceeds \(B\). No run can cover both, so the rule that assigns any residual fee of a core-high run to the core is still correct. For \(B=245\), for example, the powers in question are 49 and 41.

For 230 the core is 23. Use \(C=2s-k_0\), where \(k_0\) is the lower bound on the run count. The first four groups in the table below use inclusive ranges of \(C\). The last group is checked one subtotal at a time. The entries in the two right columns are the **initial** unresolved subtotals.

| Selection | Rows | Midpoint | Streaming |
|---|---:|---|---|
| \(C\le250\) | 935 | none | none |
| \(251\le C\le315\) | 307 | 158 | 158 |
| \(316\le C\le345\) | 58 | none | 189 |
| \(346\le C\le380\) | 21 | none | none |
| \(381\le C\) | 4 | 201, 206 | 201, 206 |

At 158, with \(n_{23}=1\), the individual arc bounds give maximum length 12 versus a minimum 13. At 189 with \(n_{23}=-1\) the individual streaming run also excludes the row. In each case [range_checks.py](range_checks.py) requires exactly one match. At 201 and 206 the individual length tests alone are insufficient.

## Reconstructing the whole word at a maximum

Use the [peak decomposition](center.md) and retain actual words instead of just their lengths. Let \(f\) and \(b\) be the highest gains approached from the left and right. Necessarily \(f-b=n_p\). There are two possibilities.

* Without an individual zero at the maximum, the word is a first arrival from the left, an integral interval, and a reversed first arrival from the right. A height-zero arrival may be empty. Use the missing mass to index all possible integral intervals, including the empty interval.
* With an individual zero at the maximum, choose that light as the central digit. On both sides there are climbs ending with a possibly empty integral interval, with first coordinate divisible by \(p\) after normalization. Take the unique missing mass as the central digit, requiring it to lie in \([1,s]\) and to be non-high. Record the aligned pieces before testing whether another gain is possible.

These enumerations allow extra possibilities, including additional visits to the maximum. For every join in the allowed length range with mass \(2s\), require equal parity sums. On the remaining words compute the original fold exactly. The midpoint program uses the recurrence \((x,y)\mapsto(rx+Ny,Nx)\), starting with \((1,1)\). The [streaming program](Peak.cs) separately generates integral segments and endpoint records, then [audit_peak.py](audit_peak.py) rechecks their matrix valuations, deduplicates the pieces, joins them and uses rational arithmetic on the resulting words. It checks for a final record count, so an incomplete export cannot pass.

| \(s\) | \(n_{23}\) | Length allowed by midpoint | Balanced joins in each check | Returns |
|---:|---:|---:|---:|---:|
| 201 | 1 | 8–20 | 36 | 0 |
| 206 | 0 | 24–27 | 0 | 0 |

The midpoint program can record the same aligned piece twice if both children are small. It can also skip a group whose greatest possible length is insufficient. Hence the two raw join counts need not agree. The final checks agree on the number passing the balance and length tests.

## Reproduction

Use a fresh PowerShell at the project root with the settings below. For each test use a clean set of variables with the `BF_` prefix. Run `.\lab.cmd Run oeis-a256174` and check the exit status and the closing lines. A timeout or a guard abort leaves that test undecided.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_SEC='2700'
~~~

* Use `BF_CHECK_BOX=230 BF_FROM=230` and `BF_CHECK_BOX=284 BF_FROM=231` to reproduce the original comparison batches. The second batch goes beyond this claim. Use `BF_RANGE_CHECKS=271` for both charge tables and the exact partition.
* Use `BF_MID=230` or `BF_PEAK=230` with `BF_RC` and `BF_EC` set to the inclusive lower and upper limits of each of the first four groups. For the singleton checks set both `BF_LS` and `BF_HS` to the subtotal. Select `BF_SIGNED=1` at 158 and `BF_SIGNED=-1` at 189. Use `BF_RC=381` at each of 201, 206, 210 and 215.
* For individual streaming checks set `BF_WINDOW=1`. At 201 and 206 also set `BF_PEAK_AUDIT=1` for the streaming method or `BF_REPLAY=1` for the midpoint method. Require the completed replay line in addition to the preliminary length report.
* For each other input in the table set `BF_MID` to that input. For those with positive remaining counts, run `BF_PEAK` separately with the same input.

## Coverage details for the streaming check

For every interval of \(j\) whole runs the outside has exactly \(k-j\) runs. Each step at a simple core prime changes height by at most one in absolute value. If the interval has absolute change at most \(g\), then \(|n_p|\le g+k-j\) by the triangle inequality. Consequently every completion satisfies \(k_1\ge k\ge k_*=\max(k_0,j+|n_p|-g)\). This is a necessary count and needs no assertion that every choice of \(k_*\) is attainable. Only integral words and atoms use the zero-change assertion. A pending light has absolute change at most one, while a climb uses its actual height.

For each prime use only the digit payments allowed on the interval, capped at the mandatory charge. When discarding isolated internal highs that cannot witness the required alignment, both neighbors are already present. Splitting cannot invalidate a credited digit, since it can only create new boundary positions. Thus the credit on a concatenation is at most the sum of the credits on the parts, even with the cap. On a complete return every mandatory charge is paid, and the allocation never exceeds the digit excess. It follows that the net excess \(C\) is nonnegative and superadditive. For any subword \(W\) of a return \(V\) this gives
\[
 C(W)+b\le C(V)+b=2s-k\le 2s-k_* .
\]
The per-digit discounts for a separate separator relax these caps. In the projective graph a cheapest path to a reachable vertex may be chosen simple by deleting cycles with nonnegative costs. At most \(p\) edges suffice on \(p+1\) vertices. Unreachable vertices need no witness. In the length bound every integral piece has an atom decomposition by the integral-word lemma. Replacing its successive atoms by the corresponding length minima only decreases the total cost, and unbounded knapsack includes this multiset. Finally the independent replay deduplicates tuples of digits within each class, before performing any rational fold. Two distinct tuples are retained even if their rational products coincide.

## Additional complete cases from 273 through 284

The same independent CPU comparison runs through 284. With `BF_RANGE_CHECKS=284` the two price implementations agree on 2,308 original rows and 1,540 after charges over 230 through 284, including 41 and 38 respectively at 272. For 273 through 284 only four inputs have any rows. The initial and remaining counts are 1 and 0 at 273, 49 and 37 at 275, 84 and 50 at 279, and 21 and 0 at 284.

The 50 remaining cases at 279 clear in one group with each of `BF_MID=279` and `BF_PEAK=279`. At 275 use a cap of 370 for the first 32. For the remainder set `BF_RC=371` and select each subtotal separately with both lower and upper limits set to that subtotal. They are 231, 232, 233, 247 and 258. The streaming tests use the ordinary charges and `BF_WINDOW=1` on each singleton. On the midpoint side the input at 247 needs `BF_CYCLIC_FEE=1`, as explained in [cyclic.md](cyclic.md). All tests finish with zero pending or undecided rows. These are informal computational exclusions.

## Additional checks from 286 through 300

The independent CPU sweep with `BF_CHECK_BOX=300 BF_FROM=286` compares all 137 original candidates with the cache. The two preparations agree on all 74 survivors and their prices using `BF_RANGE_CHECKS=300 BF_FROM=286`. The only nonempty inputs are as follows.

| \(B\) | Original | After prices |
| ---: | ---: | ---: |
| 286 | 11 | 4 |
| 290 | 2 | 0 |
| 294 | 22 | 0 |
| 295 | 1 | 0 |
| 299 | 47 | 41 |
| 300 | 54 | 29 |

At 286 and 300 all remaining inputs clear using the full groups with both `BF_MID` and `BF_PEAK`. The same checks with `BF_EC=381` clear 36 candidates at 299. For each of the five other candidates set `BF_RC=382` and set both subtotal limits to the given subtotal. The interval does not include 285.

| Subtotal | Signed height at 23 | Highest required-side arrival found by the midpoint check | Streaming joins |
| ---: | ---: | ---: | ---: |
| 230 | 14 | 2 | 1,050,773 |
| 249 | −35 | 4 | 41,777,768 |
| 251 | −20 | 4 | 86,960,989 |
| 256 | −20 | 4 | 12,449,818 |
| 258 | 18 | 3 | 31,274,543 |

All five give zero undecided with `BF_PEAK=299 BF_WINDOW=1`. The separate midpoint checks use `BF_MID=299 BF_RUN_ARC=1 BF_WIDTH=1 BF_DOMINANT=1`. For 249, 251 and 258 add `BF_SIDE=1 BF_PIVOT=1 BF_RAY=1`. See [the one-ended test and the indexing arguments](case272.md#one-required-climb). The independent price comparison also asserts the split into these exact groups.
