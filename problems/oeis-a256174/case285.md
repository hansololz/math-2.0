# The partial check at \(B=285\)

**Computational result outside Lean.** The CPU multiplier search reproduces 5,206 rows, of which 3,916 pass the two price calculations. Two word searches rule out 3,000 of those. Individual and grouped prefix searches exclude 124 additional rows. After also imposing [the sixth-count condition](moment6.md), **730 rows remain**. The latter test removes 71 of the 916 outside the word searches, 9 of which are among the 124 prefix exclusions. A remaining row is an admissible multiplier under the tests so far. It need not be realized by any word.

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

### Pending independent check

The same raw test with `BF_DIRECTION=-1` at 11 also stopped at depth 23, well below the minimum length 96 for the two remaining rows with loss allowance 9. This pass used mask 3 and `BF_SEC=72`. The 730 above include these two rows pending the CPU check. To cross-check, set `BF_GROUP285=9 BF_FROM=9 BF_PRIME=11 BF_DIRECTION=-1 BF_SEC=750` on mask 3 in a fresh shell. The subtotals are 223 and 234.
