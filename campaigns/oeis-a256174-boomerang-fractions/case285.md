# The partial check at \(B=285\)

**Computational result outside Lean.** The CPU multiplier search reproduces 5,206 rows, of which 3,916 pass the two price calculations. **137 rows remain** after the checks below. A remaining row is an admissible multiplier under these tests. It need not be realized by any word.

| Test, in accounting order | Newly excluded | Remaining |
|---|---:|---:|
| Word searches through \(C=315\) | 3,000 | 916 |
| Individual and grouped prefixes | 126 | 790 |
| [Circular sixth count](moment6.md) | 62 | 728 |
| Even cap at 2 | 9 | 719 |
| Word searches at \(316\le C\le335\) | 195 | 524 |
| Word searches at \(336\le C\le345\) | 89 | 435 |
| Word searches at \(346\le C\le365\) | 145 | 290 |
| Word searches at \(366\le C\le385\) | 101 | 189 |
| Additional rows covered by the same height bounds | 5 | 184 |
| First eleven gains at 19 with effective charge 386–398 | 43 | 141 |
| Negative exponent at 19 with loss 11 | 2 | 139 |
| Negative exponent at 13 with loss 10 | 1 | 138 |
| Negative exponent at 11 with loss 10 | 1 | 137 |

## Word searches

Let \(N=285\cdot286=2\cdot3\cdot5\cdot11\cdot13\cdot19\) and \(C=2s-k_0\). Use the [midpoint](range219.md) and [streaming](center.md) decompositions at \(p=19\). The common charges in these groups sum to 61 and each resonant separator has net cost at least 72. Each contains a string of pure high runs with vanishing continuant modulo 19. Its mass is a multiple of 19 strictly larger than its net cost, hence at least 76. In each group the following table counts integral words including the empty word.

| \(C\) | Charged rows | Integral words in each check | Additional midpoint options |
|---:|---:|---:|---|
| 0–204 | 1,119 | 10,006 | none |
| 205–276 | 1,292 | 6,668,460 | two small separators, side index |
| 277–300 | 403 | 58,470,337 | previous options plus triples and pivot index |
| 301–315 | 186 | 224,740,511 | same as 277–300 |

With \(d\) disjoint separators we need \(61+72d\le C\). Thus the four groups allow respectively at most one, two, three and three separators in a first integral closure. A closure with three separators needs at least \(3\cdot76+4=232\) units of mass. This exceeds both small cutoffs 218 and 221 in the last two groups. Two separators need only \(2\cdot76+3=155\), so the small table now needs a second construction.

### Two small separators

In [Middle.cs](Middle.cs), when the later of two small resonant intervals is registered, try both chronological orders, including one copy of the equal pair. For separators \(X,Y\), the atom sought is
\[
 i\,X\,r\,Y\,t
\]
with three light digits. The two known intervals have smaller mass than the output, so no pair is needed before registration. The list of small separators is in mass order until the small table is complete. If \(m\) denotes their combined mass, \(c\) their combined ordinary excess, \(S\) the small cutoff and \(H\) the allowed ordinary excess at the total length, then
\[
 i+r\le\min(S-m-1,H-c+2).
\]
The first inequality reserves one unit for \(t\), and the second uses its nonnegative excess. The sum of the two net prices is tested separately. The representation of a light includes one extra factor of \(p\). Divide the product through the second light by \(p\). If its top left is divisible by \(p\), there was an earlier closure, so this list of lights cannot be the history of a first closure. Otherwise it is a pending scaled light, and the [unique closing congruence](center.md) gives all choices for \(t\) by lifting its one nonzero residue.

### Three separators

When all three are small, try all ordered triples after the small table is complete. A separator larger than \(S\) can occur at most once since total mass is at most \(2S\). When it appears, put it at each of the three positions with each ordered pair of small separators. Each of the two intermediate light steps must still be pending after division by \(p\). For first lights \(i,r,u\), use \(i+r+u\le\min(2S-m-1,H-c+3)\) with the mass and ordinary excess of all three gaps. Reserve remaining net prices at each step. The last light is again enumerated by the closing congruence. No output mass at most \(S\) can be missed by reserving this entire construction for the large phase. The [side and pivot indices](case272.md) change how the resulting atoms are combined with integral sides.

## Prefix checks

### Negative exponents at 11 and 13 with loss 10

Use the prime maximizing \((|n_p|,p)\) over \(11,13,19\) in lexicographic order and the test \(k_1-|n_p|=10,\ n_p<0\). The raw prefix checks used the following bounds, including rows already covered by other tests.

| \(p\) | Rows above 315 | \(s\) cap | \(k\) floor | Energy cap | Deepest prefix | Prefixes from pairs |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 5 | 255 | 55 | 2,592,456 | 24 | 84,123,793,880 |
| 11 | 3 | 248 | 67 | 1,518,424 | 26 | 82,494,608,765 |

The minimum length exceeds the deepest prefix for each group. The two newly excluded rows have \((s,n_p,k_0,k_1)=(255,-52,55,62)\) at 13 and \((248,-66,67,76)\) at 11.

For a prefix of \(j\) digits use \(q_j=\max(0,2j+1-10)\) in the raw recurrence below. After division by \(p^{q_j}\), a new digit must solve \(xr+v=0\) modulo \(p^{q_{j+1}-q_j}\). The modulus can be 1, \(p\) or \(p^2\). Here \(x,v\) come from \(U_j,N^2U_{j-1}\), respectively. Compare these methods.

* [The first calculation](raw285.py) uses the exhaustive digit lookup table and radix \(p^8\).
* [The replay](replay285.py) reverses the order of seed digits, uses radix \(p^7\) and reads two adjacent limbs. For nonzero \(x\) modulo the new modulus, cancel a common factor of \(p\) if needed and solve for the residue using a unit inverse. The table holds inverses modulo \(p^2\), which also work modulo \(p\). For \(x=0\) keep all digits exactly when \(v=0\). The replay uses \(r(w^2+wz+z^2)\) for \(w^3-z^3\) with \(w=z+r\). It compares complete depth counts with direct arbitrary-precision CPU enumeration on four seed pairs in each group.

The two GPU calculations share the continuant update, memory handling and batch splitting in [audit13.py](audit13.py). The replay's eight limbs permit 56 base-\(p\) digits. Its depth guard is 28, above the attained depths. A two-limb read is below \(13^{14}<2^{63}\). Both programs check the carry bound and the maximum count before allocating the next batch. If a batch exceeds capacity it is discarded and partitioned recursively by disjoint seed sets or digit ranges.

Both replays reproduced the exact totals and terminal depths in the table. At 13 the last four prefixes of length 24 had no continuation. At 11 the last two of length 26 had no continuation. These are checks of two different digit solvers using the same recurrence and search bounds. A separate primitive CPU run at 13 reached its 525-second time limit and contributed no exclusion.

In separate shells from the project root, use the usual affinity and thread limits, then run `.\lab.cmd Run oeis-a256174` with the following settings. Repeat for \(p=13\) and \(p=11\), substituting its decimal value for `p`.

| Calculation | Variables |
|---|---|
| Raw | `BF_RAW285=10 BF_FROM=10 BF_PRIME=p BF_DIRECTION=-1 BF_SEC=450` |
| Replay | `BF_REDO285=p BF_SEC=450` |

### Negative exponent at 19 with loss 11

This test follows the gain search in the accounting table. For \(2s-k_0>315\), choose the lexicographic maximum of \((|n_p|,p)\) over \(p=11,13,19\). Three rows have \(p=19,\ n_{19}<0,\ k_1-|n_{19}|=11\). Two survived all the preceding tests.

| \(s\) | \((n_2,n_3,n_5,n_{11},n_{13},n_{19})\) | \(k_0\) | \(k_1\) |
|---:|---|---:|---:|
| 246 | \((78,75,57,27,-35,-69)\) | 79 | 80 |
| 266 | \((30,4,39,0,-1,-29)\) | 40 | 40 |

For all three rows use the common upper bounds \(s\le266,\ E\le2832440\) and lower bound \(k\ge40\) in the grouped prefix method below. The primitive CPU calculation visited 36,992,225,837 nodes with 2,771,568 refills. The GPU raw recurrence counted 150,197,256,530 prefixes starting from pairs. Both stopped at maximum depth 19, below the minimum length. The methods use different pruning rules and share the row selection.

Run the project launcher with `BF_FROM=11 BF_PRIME=19 BF_DIRECTION=-1` and either `BF_GROUP285=11 BF_SEC=2640` or `BF_RAW285=11 BF_SEC=670` in fresh shells. For the complete partition use `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160`. The scripts run with the affinity settings in the reproduction section.

### Individual rows

Among the 916 rows with \(C>315\), choose a prime maximizing \((|n_p|,p)\) in lexicographic order over \(11,13,19\). For the 74 with \(k_1-|n_p|\le6\), use [the prefix test](prefix.md) at that prime. In the raw computation replace the actual length by \(k_1\) for the required divisibility and by \(k_0\) for the minimum mass outside the prefix. In the primitive computation use an initial loss budget of \(k_1-|n_p|\). Both are relaxations. Both checks return pending if they reach depth \(k_0-1\) or exceed a node limit. In fact both exhaust all these rows, with 61,117,794 visited prefixes in each implementation including the empty ones.

### Groups with a larger loss allowance

For each fixed prime and sign, [group285.py](group285.py) uses the largest loss allowance, maximum subtotal and maximum energy in the group. It also uses the smallest lower bound on the number of runs. At any prefix the unused mass of the active parity must accommodate at least half the remaining runs rounded down. This bound only weakens if the subtotal increases and the lower length bound decreases. The area check uses the bound on twice-area given by the largest subtotal, by the pair estimate in [range219.md](range219.md). The time available after a prefix increases if the subtotal does. Thus all members of the group are covered.

[Gain13.cs](Gain13.cs) applies the primitive check at the selected prime with two base-\(p^{10}\) words per coordinate. The initial negative bottom is stored as a residue. When \(p^2\) is an available digit, a high following a drop can already restore a top divisible by \(p\). In that case the loss rule only charges three units for the drop and the following step. The residue zero for a high divided by \(p\) must also be tried, starting with digit \(p^2\). [raw285.py](raw285.py) separately checks the raw continuants using [the digit progression table](audit13.py) with eight limbs in base \(p^8\) at 11 and 13, and base \(19^6\) at 19. Each recurrence uses residues even when the second seed coordinate is negative. It stops with an error on reaching the lesser of \(k_0-1\) and half the available base-\(p\) precision.

For \(7\le k_1-|n_p|\le8\), the group sizes in order \((19,+),(19,-),(13,+),(13,-),(11,+),(11,-)\) are 6, 7, 6, 4, 5, 3. All 31 pass both prefix exclusions. Of these, 29 survive the circular test.

The same two checks exclude four more rows at 13 with loss allowance 9 and ten at 19 with loss allowance 9 or 10. Each survives the circular bound. At 19, for example, both searches ended by depth 17 in each orientation, whereas the two lower length bounds were 58 and 80.

## Reproduction

Use fresh shells and [the common setup](range271.md#reproduction), then invoke `.\lab.cmd Run oeis-a256174` for each test. Set the environment variables as in the other finite checks.

* Use `BF_CHECK_BOX=285 BF_FROM=285 BF_SEC=5500` for the lattice and `BF_RANGE_CHECKS=300 BF_FROM=230 BF_SEC=250` for prices and intersections.
* For each group in the table use `BF_RC` and `BF_EC` equal to the lower and upper limits, and `BF_SEC=2400`. Run once with `BF_PEAK=285` and once with `BF_MID=285`. For midpoint only, the options for the second group are `BF_TWO_SMALL=1 BF_SIDE=1`, and for groups three and four also set `BF_THREE=1 BF_PIVOT=1`.
* In the third group the streaming run leaves a single row pending. Repeat its settings with `BF_LS=162 BF_HS=162 BF_SIGNED=-4 BF_WINDOW=1`. The singleton run leaves zero undecided.
* For [prefix285.py](prefix285.py) use `BF_PREFIX285=6 BF_LIMIT=50000000 BF_SEC=520`. Require the final comparison with 74 exclusions of 74 and 67 additional to the circular test. Use separate time allowances if needed, and check the final counts in each case.
* For the groups use `BF_GROUP285=8 BF_SEC=520` on mask 3 and `BF_RAW285=8 BF_SEC=180` on mask 12. Each should complete all six groups.
* Set `BF_FROM=9 BF_PRIME=13` and run the two group drivers separately with upper limit 9, then use `BF_FROM=9 BF_PRIME=19` with upper limit 10. Allow `BF_SEC=750` for the CPU and `BF_SEC=240` for the GPU.
* Use `BF_FROM=9 BF_PRIME=11 BF_DIRECTION=1` with `BF_GROUP285=9 BF_SEC=550` and independently `BF_RAW285=9 BF_SEC=220`. Both finish at depth 25 on five rows. To list the full partition use `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=100`.

### Negative exponent at 11

Both tests with `BF_DIRECTION=-1` at 11 stopped at depth 23, well below the minimum length 96 for the two rows with loss allowance 9 and subtotals 223 and 234. The raw pass used mask 3 and `BF_SEC=72`, counting 7,896,978,981 prefixes from pairs. For the independent CPU check set `BF_GROUP285=9 BF_FROM=9 BF_PRIME=11 BF_DIRECTION=-1 BF_SEC=750` on mask 3 in a fresh shell. The primitive calculation visited 4,667,156,040 nodes, with maximum energy 3,123,276 and subtotal cap 234.

### Even cap at 2

Let \(N=2T\) with \(T\) odd, and let \(K\) be any even upper bound for the number of runs in a nonempty balanced return. Then \(|n_2|+2\le K\). This is **Lean-verified** as `Boomerang.Projection.Cyclic.even_cap` in [Proof.lean](Proof.lean). The application to the saved rows is a separate computation.

To see the bound, multiply each symmetric run matrix by \(N\) at odd runs and by \(T\) at even runs. The resulting matrices are integral. If every digit were odd, their nonempty product would reduce to the projection onto the first coordinate modulo two and could not have equal row sums. With \(h\ge1\) even runs, the full scaling factor has valuation \(k-h\). The two eigenvalues of the scaled product are rational algebraic integers, since one is the scaled row sum and the other is the trace minus that row sum. Before scaling their valuations are opposite by the unit determinant up to sign. Hence \(|n_2|\le k-h\). The total sum of the digits is even, so \(k-h\) is even and strictly smaller than \(K\).

For 285 take \(T=40755\), \(K=572-2s\). In [range_checks.py](range_checks.py) the nine exclusions after the other tests have \(k_0=k_1=K\) and \(|n_2|=K-1\). Their pairs \((s,n_2)\) are (223,−125), (224,123), (225,121), (230,−111), (232,107), (237,97), (238,−95) twice with different remaining exponents, and (262,47).

## Extending the word searches beyond 315

The [uniform price check](fees285.py) uses **actual** length \(k\), which can be smaller than the row cap \(k_1\). For each prime in \(11,13,19\), let the target weight \(w\) be \(3,5,4\), respectively. Suppose \(k-|n_p|<w\). Only rows with \(k_0\le |n_p|+w-1\) can occur under this hypothesis. Apply the raw and primitive [prefix checks](prefix.md) with loss budget \(w-1\) to each sign separately, taking the largest subtotal and energy and smallest lower length bound among these rows. This argument only excludes short lengths within a row. It applies even if \(k_1-|n_p|\) is much larger.

Both checks exhaust all six groups over the 916 charged rows beyond 315. In increasing prime order, negative sign first, the deepest prefixes have lengths 10, 10, 14, 15, 5, 8. Thus \(k-|n_p|\ge w\). By the [cyclic test](cyclic.md), either there are at least \(w\) high runs, or some cyclic block of highs has a vanishing continuant. Every list of positive integers with sum below \(w\) has nonzero continuant at that prime with parameter \((N/p)^2\), checked by composition enumeration. In either case assign
\[
 (p-1)\min(w,r/p)
\]
to a multiple \(r\) of \(p\), zero otherwise. The total for the prime is at least \((p-1)w\). At 2, 3 and 5 the same payment with \(w=1\) suffices by the high-run requirement. Summing the six payments never exceeds \(r-1\) for \(1\le r<285\).

This raises the common charge outside 19 to \(1+2+4+30+60=97\). The net price of a separator at 19 is still at least 72 and its mass at least 76. In particular four disjoint separators would need \(97+288=385\) excess. With a small cutoff of 226 a first closure containing three separators is still large, since its mass is at least 232.

| \(C\) | Charged rows | Integral words including empty | Maximum gains from the two ends |
|---:|---:|---:|---:|
| 316–335 | 249 | 123,765,075 | 5, 6 |

Both checks exclude all 249 rows. The previous exclusions overlap on 34 prefix rows, 17 further circular rows and 3 further parity rows. Thus the new exclusions number \(249-34-17-3=195\).

Reproduce with `BF_FEES285=1 BF_SEC=125`. Then run the streaming and midpoint checks as for the 301–315 group, replacing the limits by `BF_RC=316 BF_EC=335`, and setting `BF_FEES_EXT=1` for both. The streaming count includes the empty word and the midpoint count omits it. Check the overlap with `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160`.

### Length bounds for the next groups

For \(336\le C\le400\) the same conditioning with loss budget 7 gives \(k\ge |n_p|+8\) for each of \(11,13,19\). The [group driver](group285.py) checks these cases with `BF_LENGTH285=400 BF_GROUP285=7 BF_SEC=600` and independently `BF_LENGTH285=400 BF_RAW285=7 BF_SEC=240`. Both computations reach the depths shown. The groups can overlap.

| Prime | Sign | Rows | Subtotal cap | Minimum length | Maximum energy | Depth |
|---:|:---:|---:|---:|---:|---:|---:|
| 19 | + | 45 | 240 | 50 | 3,958,818 | 13 |
| 19 | − | 38 | 241 | 50 | 4,659,602 | 12 |
| 13 | + | 59 | 240 | 75 | 4,362,902 | 18 |
| 13 | − | 53 | 242 | 60 | 3,918,808 | 18 |
| 11 | + | 43 | 241 | 61 | 4,659,602 | 21 |
| 11 | − | 44 | 241 | 42 | 4,779,794 | 21 |

The optional `BF_EXTRA285=1` uses the original \(C\) to select rows before raising the length floor. At 11 and 13 it credits an isolated internal multiple of \(p\) not divisible by \(p^2\) by only \(\lceil (p-1)w/8\rceil\), respectively 4 and 8. It cannot be part of a vanishing maximal block. In the equality alternative there are at least eight highs. On concatenation each previously isolated internal digit stays isolated, so the credits are subadditive and the net cost remains superadditive.

At 5 the target increases to two units. If there is just one multiple of 5 and that digit is 5, its singleton continuant does not vanish. Consequently \(|n_5|=k-1\). In its gain orientation every other digit must gain. From a unit top a light cannot gain, forcing the 5 to occur first. Its successor can gain only if \(1\pm N/5\equiv0\pmod5\), impossible since \(N/5\equiv2\). This proves the payment of 8. To avoid overlap the 13 payment on 65 decreases to 48. A string containing 65 and any other 13-high costs at least 60, and 65 alone does not vanish. The modified allocation is checked in the same fee script. The common charge outside 19 is now 101.

### Two units at a prime power

**Lean-verified** as `Boomerang.Projection.Cyclic.two_units` and `five285` in [Proof.lean](Proof.lean). Let \(q=p^e\), \(p\) prime and \(N=qT\) with \(T>0\). Suppose \(p\nmid 1+T\) and \(p\) is coprime to \(1-T\). In any nonempty positive run list returning to 1, count zero on nonmultiples of \(q\), one on \(q\) itself, and two on every larger multiple. The total is at least two. This requires neither balance nor a bound on the number of moves.

Multiply each digit matrix by \(N/\gcd(q,r)\) to obtain an integer matrix. Modulo \(p\), each nonmultiple acts by \((x,y)\mapsto (c x,0)\) with \(c\ne0\). If there is only one multiple and it equals \(q\), its action is \((x,y)\mapsto (x+Ty,Tx)\). Its input is either \((1,1)\) or \((x,0)\) with \(x\ne0\). In either case the new top is nonzero and the coordinates are different. Subsequent nonmultiples keep them different. The same contradiction holds with no multiple at all. For the input 285, take \(q=5\) and \(T=16302\). The computation charges four times this count.

### The group from 336 to 345

Use `BF_RC=336 BF_EC=345 BF_FEES_EXT=1 BF_EXTRA285=1 BF_SEC=4400`. With `BF_PEAK=285` or `BF_MID=285 BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1`, both searches rule out all 109 rows in this group and count 62,302,799 integral words including empty. The maximum gain on each side is five. The small cutoff is 229, below 232, and four separators would require at least 389 excess. The original partition leaves 89 of these 109 rows unresolved before this test.

### The group from 346 to 365

The [streaming search](Window.cs) and the [midpoint search](Middle.cs) exclude all 187 input rows. Only 145 of these were still open in the partition. Both programs use the updated length condition for \(C\) through 400 and charge \(1,2,8,30,60\) at \(2,3,5,11,13\). The input selection uses \(C\) before updating the minimum length. The effective charge is set inside each program. The ordinary excess of a resonant separator is at least 74 and its excess after discounts is at least 72. Four such separators would require at least \(101+4\cdot72=389\).

The midpoint calculation now allows a first closure with three separators even in its small table. The minimum mass is 232, so this matters for the last two batches. Separators enter this table in order of mass. When a new separator arrives, try every ordered triple containing it and two separators already in the table, including the new one. With repetitions, place the new one in its first occurrence. This covers the triple at registration of its last distinct member. Check the first three intervening or outer light digits by enumeration and the closing light by the same residue rule as for a large closure. The large calculation still tries all ordered triples of small separators as well as every placement of a single larger separator.

To limit storage, the midpoint calculation groups several prefixes produced in the same step. For a light digit \(r\) that fails to raise the height, the two new coordinates are \(rf+d,Nf\) with projective index 19. Store the common word before \(r\), its mass, sign, height and the integers \(f,d\) once. Encode the separate endings as \(512c+r\), where \(c\) is net cost and \(1\le r<512\). The code checks the index, digit range and nonnegative cost. The sorted encodings allow a cost cutoff. Each allowed ending is decoded and the full vector restored before a later join. All immediate joins in the small table still take place when the prefix is created.

| Method | Subtotals | Rows | Tests or joins | Largest surplus over the required length |
|---|---:|---:|---:|---:|
| Streaming | All | 187 | 998,759,458 | No pending row |
| Midpoint | Up to 230 | 150 | 2,110,441,760 | −40 |
| Midpoint | 231–232 | 25 | 2,116,953,569 | −55 |
| Midpoint | 233–234 | 12 | 2,118,228,837 | −64 |

Both methods find upper bounds of six and seven for the gains at the two ends across the group. Their intermediate word counts need not agree. They use different envelopes and energy tests. In particular, the streaming test includes the shortest return to the initial height in its translated energy bound. The midpoint test on a free substring uses the translated energy of the substring alone.

Use fresh PowerShell processes at the project root with the usual affinity mask 3 and single-thread settings. Each invocation uses `.\lab.cmd Run oeis-a256174`. Require a successful exit and zero pending rows.

* Set `BF_NET=285 BF_NET285=1 BF_COMPACT=1 BF_RC=346 BF_EC=365 BF_SEC=5300` for the streaming check.
* Set `BF_MID=285 BF_RC=346 BF_EC=365 BF_FEES_EXT=1 BF_TWO_SMALL=1 BF_THREE=1 BF_SIDE=1 BF_PIVOT=1 BF_EXTRA285=1 BF_PACK285=1 BF_SEC=5600`. Run three times with `BF_HS=230`, `BF_LS=231 BF_HS=232` and `BF_LS=233 BF_HS=234`, respectively.
* Set `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160` to audit the resulting partition.

### The group from 366 to 385

The two searches excluded all 132 inputs in this group. Of these, 31 already had another exclusion. The streaming program made 5,856,770,898 joins with no undecided input. The midpoint program made 6,881,456,358 tests and obtained a maximum surplus of −48 over the required length. Both give upper bounds of seven and eight on the gains from the two ends. As above, the effective charge is at most 385, below the 389 necessary for four separators.

The midpoint program caches the four entries of a matrix modulo \(19^2\). This suffices to evaluate a product entry modulo 19 and a divisible entry divided by 19 modulo 19. The closing light uses just these two residues. The full product is still formed for each surviving closure. Before doing that, reject a closing digit if its cost after the maximum possible credits already exceeds the remaining allowance. Credits on a concatenation cannot exceed the sum of credits on its pieces, since each credit is capped and isolated interior digits stay isolated.

Reproduce the previous two searches using the full subtotal range, with BF_RC=366, BF_EC=385 and BF_SEC=17700 in each. Set BF_FUSE285=1 in the midpoint run. The same partition audit counts the overlaps and verifies 189 remaining inputs.

### Reusing the height bounds

For seven additional inputs, the stronger length floor below brings the effective excess within 385 and \(|n_{19}|>8\). Two already have other exclusions. To use the earlier streaming result, [envelope285.py](envelope285.py) checks each remaining length allowance, parity budget and energy ceiling against the maxima for the 132 inputs above. It does this for subwords of length \(j\) and height change bounded by \(g\), for \(0\le g\le9,\ j-g\le59\). This suffices as follows.

The [streaming search](center.md) needs to reach at most the first nine gains from either end to contradict its output bounds of seven and eight. Every atom in its output has ordinary excess at least seven times its length, as seen in the printed minima. This fact transfers by induction on atom length. A high singleton costs at least 18. For any first integral closure, every integral gap consists of shorter atoms. Their total length is at most \(\lfloor385/7\rfloor=55\). Each disjoint resonant gap costs at least 72 after credits. There are at most three such gaps since \(101+4\cdot72>385\). Thus the closure uses at most four additional lights and has length at most 59, as does each intermediate pending light product. All its tests are within the checked envelope, so the printed atom bound applies to it as well.

All integral concatenations then have length at most 55. Through the ninth gain each individual zero before a gain needs another resonant gap, so removing the gains leaves at most \(55+3=58\) digits. This accounts for all intermediate objects tested in constructing the two ascents. The same common price table and subtotal bound 239 apply. Hence the old height bounds exclude all seven rows. Run BF_ENVELOPE285=1 and the partition audit above to verify the comparisons and count the five new exclusions.

### Checking a prescribed number of gains

Use the [streaming description](center.md), with the price table above and core prime 19. A return with \(|n_{19}|\ge l\) requires the first \(l\) gains to be attainable from at least one of the two ends. Take the end from which the total height change is positive and stop on the first arrival at \(l\). Pair each decrease with its first return to the preceding height. The paired portions are integral intervals. What remains consists of individual zero and gain steps separated by integral intervals, giving a G object ending in a gain. A zero at the end of an intermediate G must leave room for another resonant separator. This argument uses no estimate on how many separators fit across the complete word.

The check in [Window.cs](Window.cs) with `BF_CLIMB285` set to \(l\) verifies the valuation condition on every input row and stops with an error if either orientation attains \(l\). The small objects are those with twice their net cost at most the excess ceiling minus the common price 101. Net cost is superadditive, so the small and large split in [the streaming argument](center.md) works with this threshold. Only objects in the small table are kept permanently.

#### Reserving the input to a large integral interval

For an integral interval I write its key for the ray annihilated by its top row modulo 19. In the grammar for a G ending at a gain, an I can have other atoms prepended to it. Once this stops, the resulting interval either serves as R in a closure or follows a G before a light. Thus its input is the ray of \((1,0)\) in the former case and the output ray of a G in the latter. A nonsingleton atom contains a resonant gap with net cost at least 72. A G of net cost below 72 is small for this search.

Consequently a lower bound on the net cost outside a large I can be computed as follows. Start the ray of \((1,0)\) at zero and all other rays at 72. Lower each entry by the minimum known small G cost there if cheaper. Relax the edges of single high digits with their discounted net costs. These are nonnegative, so a shortest simple path uses at most 19 edges on the 20 rays. Any route costing less than 72 in the preceding paragraph is included. The capped distance to the **input key of I** can be added to the net cost of I. The check uses this only for a prescribed ascent. It would need a separate justification if an I could finish the search without a following exposed light.

#### Arithmetic in the streaming pass

The fast option stores a matrix for integral intervals, atoms and pending products, or a column for G. With raw digit matrix having rows \((r,N),(N,0)\), the normalization divides the raw product by \(19^j\) for an integral interval or atom of length \(j\), by \(19^{j-1}\) for a pending product and by \(19^{j+g}\) for G of gain \(g\) starting at \((1,\pm1)\). In particular, a new light requires division by 19 or \(19^2\). A test of alignment or closure reads only residues modulo \(19^2\).

Write \(B_0=19^7=893871739\). Keep two digits in this radix initially, reducing to the smaller available precision when joining, then subtract the powers consumed by division. For two products added in one matrix entry the upper digit uses four products of integers below \(B_0\) and a carry below \(2B_0\), within signed 64 bits. Appending the last digit uses coefficients at most 81510. If only the lower digit remains, multiply directly modulo the available power. Before storing a result with modulus below \(19^2\), rebuild the complete word with arbitrary-precision integers and restore both digits.

The five uncapped payments fit separate ten-bit fields because their sum is bounded by the ordinary excess, below 512. Joining two words and an optional last digit can create new isolated interior payments at 11 and 13 only at the last digit of the left input or the first or last digit of the right input. Apply the existing discounts there before capping each total. The area and energy are updated by translation and reflection at the junction. The first digit bound \(2r\le s\) comes from [the endpoint argument](twice-power.md) and the bound \(r^3\le 2E\) from [the approach and return to zero](case220.md#remaining-charges-from-the-projective-ray).

With `BF_TRACE285=1`, sampled streamed objects are rescanned for area, energy, height and net cost, then compared with the raw arbitrary-precision recurrence. The direct and cached versions agreed on 73,421,951 joins in the six-row control. With the input reservation enabled, the fast search and a separate baseline also agreed on both gain minima through gain five for 18 inputs at charges 336 and 337.

#### Effective charges 386 to 398

For rows with \(336\le 2s-k_0\le502\), put
\[
 k_*=\max(k_0,8+\max(|n_{11}|,|n_{13}|,|n_{19}|)).
\]
Use the length bound below. Select \(386\le 2s-k_*\le398\) and \(|n_{19}|\ge11\). The largest effective charge among the 55 inputs is 397. The streaming pass made 16,125,518,103 joins, with 283,845,223 refills and 80,498 residue controls. Its two largest gains were 7 and 8. No input could attain the required 11. Of these 55 rows, 43 were still open. The other twelve had earlier exclusions. This step has the arithmetic controls above and a separate check of the partition. It has no full midpoint replay.

Use a fresh shell at the project root with the [usual setup](range271.md#reproduction).

~~~powershell
$env:BF_NET='285'
$env:BF_NET285='1'
$env:BF_COMPACT='1'
$env:BF_FAST285='1'
$env:BF_TRACE285='1'
$env:BF_CONTEXT='1'
$env:BF_CLIMB285='11'
$env:BF_RC='386'
$env:BF_EC='398'
$env:BF_SEC='9900'
.\lab.cmd Run oeis-a256174
~~~

Require a successful exit and the message that climb 11 is excluded at both ends for 55 inputs. In a separate shell use `BF_RANGE_CHECKS=300 BF_FROM=230 BF_LIST285=1 BF_SEC=160` with the same launcher to check the accounting.

### Joint price of four separators

Each resonant gap contains a pure high block with vanishing continuant modulo 19. The only such blocks with sum at most five in units of 19 are \((19,57)\) and \((57,19)\), by direct enumeration. Four of these have ordinary excess 296 and can take only two units of credit in total, both at 3. Including the common fee of 101 gives \(296-2+101=395\). A more expensive block has sum at least six in units of 19. The same checker verifies that each multiple \(r\) of 19 has discounted price at least \(17\min(6,r/19)\), so this block costs at least 102. Alongside three other blocks that gives at least \(101+102+3\cdot72>395\). Consequently four disjoint resonant gaps require at least 395 excess.

### Actual length through \(C=502\)

For all charged inputs with \(336\le C\le502\), any return has
\[
 k\ge |n_p|+8\qquad (p=11,13,19).
\]
This is an informal computational bound. It sharpens the length intervals without eliminating a whole row by itself. The [prefix lemma](prefix.md) and the first step at a unit top already give \(k\ge |n_p|+1\). For each prime and sign retain the inputs whose minimum length is at most \(|n_p|+7\). Condition on actual lengths \(k\le|n_p|+7\). When the lower bound is below 28 split at 28, so the part below 28 has loss at most \(\min(7,27-|n_p|)\). A nonpositive loss cap is impossible. Only the positive 11 group requires a smaller cap. The short row there has \(s=259,\ n_{11}=22\).

| Prime and sign | Loss cap | Subtotal cap | Minimum length | Energy cap | Primitive depth | Raw depth |
|---|---:|---:|---:|---:|---:|---:|
| 19 + | 7 | 263 | 29 | 5,553,126 | 14 | 15 |
| 19 − | 7 | 261 | 22 | 4,999,336 | 13 | 14 |
| 13 + | 7 | 257 | 41 | 4,362,902 | 19 | 20 |
| 13 − | 7 | 267 | 32 | 6,115,458 | 19 | 20 |
| 11 + | 7 | 260 | 28 | 6,556,544 | 23 | 23 |
| 11 + | 5 | 259 | 23 | 3,516,218 | 18 | 19 |
| 11 − | 7 | 263 | 29 | 5,087,336 | 23 | 24 |

The two calculations use the same group selection. [Gain13.cs](Gain13.cs) divides out the actual common power after each step and uses the area bound. The independent arithmetic in [RawLength.cs](RawLength.cs) keeps unscaled continuants
\[
 U_0=1,\quad U_1=r_1\pm N,\quad U_{j+1}=r_{j+1}U_j+N^2 U_{j-1}.
\]
For the loss cap \(d\) write \(q_j=\max(0,2j+1-d)\). These exponents are even. For \(q_{j+1}>0\), divide the congruence \(U_{j+1}=0\bmod p^{q_{j+1}}\) by \(p^{q_j}\). The coefficient of the next digit is \(U_j/p^{q_j}\bmod p^2\). For \(j>0\) the other term is zero modulo \(p^2\) when \(q_j=0\), and otherwise it is \((N/p)^2 U_{j-1}/p^{q_{j-1}}\). A table generated from all positive residues \(1,\ldots,p^2\) gives the digit progression. Its step is \(p^2/\gcd(p^2,U_j/p^{q_j})\).

Raw continuants use radix \(P=p^6\). Two consecutive digits starting at any even exponent are in one limb. Compute missing limbs from the two previous continuants with ordinary carries, using the nonnegative remainder for a negative seed. The carry has magnitude at most \(N^2+285\) by induction. The signed 64-bit bound \((N^2+286)P<2^{63}\) holds even at 19. For each group the code compares 100 random 48-digit inputs with full integers using seed \(81510+\operatorname{sign}(n_p)p\). The depth guard rejects any inconclusive search. At a prefix it reserves the minimum remaining mass of the current color and the energy required to come back to zero.

To reproduce from the project root set `BF_LENGTH285=502 BF_SPLIT_K=28 BF_GROUP285=7 BF_SEC=450` with affinity 12 and the usual single-thread settings. Run `.\lab.cmd Run oeis-a256174` for the primitive check and again adding `BF_RAW_LENGTH=1` for the raw check. The optional `BF_PRIME` selects one prime. Require the completion line and a zero exit status.
