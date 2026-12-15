# All run counts through B = 219

**Informal computational proof.** For every positive integer \(B\le219\), the shortest return takes \(2B+2\) moves. This extends [the first 200 cases](finite.md). It uses exact arithmetic outside Lean for the enumeration.

## What was checked

Use the construction in [the statement](problem.md). The reduction, multiplier lattice, alternating-subsequence tests, charges and integral-word lemma of [finite.md](finite.md) apply unchanged. In addition require \(2|d_2|<s\), which follows from \(4\max(U,V)<2s^2+s\), \(U+V=s^2\), \(d_2=\pm(U-V)\) by the pair bound in [Proof.lean](Proof.lean). The ellipsoid enumeration with exact rational moment tests in [audit_sieve.py](audit_sieve.py) reproduced the sorted list of all remaining multipliers and moment options for every \(201\le B\le229\) in [the GPU cache](box-201-300.jsonl). The cache is an intermediate data file. Reproduction only needs the CPU.

| B in the extension | After moment tests | After charges | After midpoint test |
|---:|---:|---:|---:|
| 203 | 13 | 6 | 0 |
| 204 | 8 | 0 | 0 |
| 209 | 1300 | 1051 | 0 |
| 219 | 9 | 0 | 0 |
| All other B from 201 to 219 | 0 | 0 | 0 |

Only the initial multiplier comparison extends past 219 here. The price computation in [mid.py](mid.py) retains every nondominated pair of expenditures on the two parities at each projective ray. Moving from a given state costs the same for each possible next high digit regardless of prior expenditures, so dominance preserves every minimum. Powers are priced as in finite.md. At the boundary the initial bottom/top ratio is the sign determined by the prime's exponent. Internally it starts at zero. The boundary flag allows a smaller size limit on the first digit only. A state with zero top is terminal. The all-high exception is included for zero exponent when the subtotal is divisible by the power.

## Independent midpoint enumeration

[Peak.cs](Peak.cs) was the discovery implementation for 209. The checker [Middle.cs](Middle.cs) uses a different enumeration of integral products. It shares the [mathematical decomposition at the maximum](center.md), and for individual cases the [two block inequalities](arc.md). Only simple core primes \(p=29\) at 203 and \(p=19\) at 209 are needed. All other primes use their full maximal powers when assigning prices. The extra initial-digit condition in the checker is enabled only for a simple prime.

Write \(S\) for the maximum subtotal of an input batch, \(C\) for the maximum \(2s-k_0\), \(b\) for the total common required prices at the non-core primes. Discount each core-high digit by all its payments to the non-core primes. The sum of the resulting costs on a high block is a lower bound on its net cost even when the payments exceed the requirements. The shortest path from the ray of \((1,0)\) to the ray of \((0,1)\) in the high-digit graph costs at least \(\rho'=168\) at 203 and \(\rho'=108\) at 209 in the batches here. Relaxation for \(p\) passes suffices on \(p+1\) vertices with nonnegative costs. Every resonant word R contains a contiguous pure-high block with such vanishing top left. In particular its mass is at least \(\rho'+1\).

By the integral-word lemma every atom is high or a first closure of a light across one or more disjoint R separators. Three such separators would require \(3\rho'+b\le C\). Where this bound does not exclude three, the checker requires \(k_1-|n_p|<7\) on every input, since three separators and four lights would already take seven steps of zero net height change. Thus each non-high atom has one of the forms
\[
  r\,R\,t,\qquad r\,R\,j\,R'\,t
\]
with individual lights \(r,j,t\). The second form has a light partial product through \(j\). Its reversal also has a light partial product through \(j\). Otherwise multiplying an integral product by an integral gap and a light could not yield an integral product. Transposition preserves integrality and the top-left condition because the original run matrices are symmetric. In the second form at least one of \(R,R'\) has mass at most \(S\). For a large first separator the checker therefore emits the reversal as well. All unanchored tests are invariant under reversal. The last digit is selected by the unique residue test from [center.md](center.md). All divisions producing an integral closure are checked for exactness.

For any integral word fix a decomposition into atoms. The first atom that brings the mass to at least half of the entire word is its pivot in this decomposition. With the two side masses \(l,r\) and pivot mass \(a\), the exact conditions are \(l-r<a\) and \(r-l\le a\). Both sides are integral words of mass at most \(S\). Build all integral words through \(S\) in increasing mass. In this phase even two disjoint separators cannot fit because \(2\rho'>S\). Any new small R generates its single-separator closures at strictly larger masses. Next enumerate large words using small pivots, and build the large pivots using the stored separators. Whenever a new large R appears, generate its closures immediately, trying all allowed short second separators. A pivot larger than \(S\) has side masses summing to strictly less than \(S\), and every such pair of integral sides is available. This proves coverage by induction on mass. The midpoint is particular to a decomposition, so repeated generation would be harmless.

Enumerate both climbing prefixes as in center.md. A prefix ends with a single light after a previous prefix and an integral interval. The table through \(S\) contains all smaller inputs needed to construct the short prefixes. A larger prefix either crosses the cutoff in the last light or has exactly one already large input. On a join record a possible zero at the maximum before demanding a further step. In particular an aligned input need not have a subsequent gain. Keep the greatest possible length at each mass, gain and direction. The two convolutions in the checker combine the lengths of two first arrivals with one integral gap, or the lengths of two aligned approaches with one non-high digit. The net height difference must equal \(n_p\) and total mass must equal \(2s\). Even if these lengths derive from different input rows their sum is an upper bound. A value below \(k_0\) excludes the input. When no split is possible the reported upper bound is −1.

## Batch coverage

Here \(c=2s-k_0\) is the excess cap for an individual row. For 209 the following disjoint groups cover all 1051 rows after charges. Counts of nonempty integral products in the first four rows agree with the streaming implementation, which also counts the empty product.

| Selection at 209 | Rows | Nonempty integral products | Undecided |
|---|---:|---:|---:|
| \(c\le252\) | 905 | 265677 | 0 |
| \(253\le c\le285\) | 94 | 3953207 | 0 |
| \(286\le c\le311\) | 29 | 28756991 | 0 |
| \(c\ge312,\ s\le188\) | 20 | 268156873 | 1 |
| \(s=191\) | 1 | 68451 | 0 |
| \(s=194\) | 1 | 1694927 | 0 |
| \(s=202\) | 1 | 3598 | 0 |

The one unresolved row from the fourth batch has \(s=185\), exponents \((-8,9,-28,16,4,0)\) in increasing prime order, and \(29\le k\le50\). Its only moment option is \((D_3,|d_2|,D_4)=(1822178,27,44265456)\). The singleton pass gives 159064 nonempty integral products and an upper bound of 27 runs. At 203 one pass gives 8281 nonempty products and no remaining row.

## Reproduction

Use a fresh PowerShell at the project root. Run the earlier check from finite.md as needed. The following commands verify the extension. The C# checker compiles in memory with checked arithmetic. An exception, a timeout or lack of the final count gives no exclusion. The two largest passes took about ten minutes each on the test machine. No GPU or network is needed to check the cache or run the midpoint search.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_SEC='1200'
$env:BF_FROM='201'
$env:BF_CHECK_BOX='229'
.\lab.cmd Run oeis-a256174
# Require exit 0 and all 1346 matches through 229.
Remove-Item Env:\BF_CHECK_BOX
foreach ($i in 203,204,219) {
    $env:BF_MID="$i"
    .\lab.cmd Run oeis-a256174
    if ($LASTEXITCODE) { throw 'incomplete' }
}
$env:BF_MID='209'
foreach ($pair in @(@(0,252),@(253,285),@(286,311))) {
    $env:BF_RC="$($pair[0])"
    $env:BF_EC="$($pair[1])"
    .\lab.cmd Run oeis-a256174
    if ($LASTEXITCODE) { throw 'incomplete' }
}
Remove-Item Env:\BF_EC
$env:BF_RC='312'
$env:BF_HS='188'
.\lab.cmd Run oeis-a256174
# Require exactly the pending row described above.
Remove-Item Env:\BF_RC
foreach ($i in 191,194,202,185) {
    $env:BF_HS="$i"
    $env:BF_LS="$i"
    if ($i -eq 185) { $env:BF_SIGNED='0' }
    .\lab.cmd Run oeis-a256174
    if ($LASTEXITCODE) { throw 'incomplete' }
}
~~~

The result relies on the reductions and finite programs together. No general lower bound in \(B\) follows from this extension.

## Separate interval from 221 to 229

The same argument also gives the exact minimum at every \(221\le B\le229\). The multiplier cache was checked through 229 as above. The independent range program finds six candidates at 221, eliminates one by charges and the remaining five by heights at 37. None remains for 222 through 229. The calculation skips 220, which remains open in this campaign. See the 2026-12-14 [log](log.md).

Use a fresh shell in the repository root and require the range completion line and exit zero.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_DIRECT='1'
$env:BF_FROM='221'
$env:BF_VERIFY_RANGE='229'
$env:BF_SEC='240'
.\lab.cmd Run oeis-a256174
~~~
