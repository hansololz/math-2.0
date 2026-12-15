# Ten runs through B = 100,000

**Informal computational proof.** For every \(1\le B\le100,000\), a return shorter than \(2B+2\) at \(N=B(B+1)\), if one exists, would have to use at least eleven runs of additions in its reduced positive list. This also excludes shorter words with at most ten blocks of additions before normalization, since cancelling redundant inversions can only merge blocks. The cases through 219 are already covered for all run counts by [the earlier verification](range219.md). Here we cover \(220\le B\le100,000\). The statement concerns shorter words. It uses the move budget, which can matter for the last few possible subtotals at a given run count.

## Bounds for the multiplier

Use the balanced list reduction and the multiplier argument of [the first finite check](finite.md). For \(k\) runs the subtotal \(s\) and multiplier \(L>1\) satisfy
\[
 4\le k,\qquad s<B,\qquad 2s+k\le2B+2,\qquad
 L=\prod_{p^e\parallel N}p^{z_p}.
\]
For each \(q=p^e\parallel N\) put \(h_p=2\) if \(2pq>3B+1\), and \(h_p=1\) otherwise. At least \(h_p\) runs are multiples of \(q\), by the one-high argument in [finite.md](finite.md) and [the adjacent-product theorem](adjacent.md). Each such run leaves the minimum valuation of the coordinate pair unchanged at \(p\). Every other run changes it by at most \(e\) since the matrix and its inverse have entries in \(p^{-e}\mathbb Z_p\). Consequently
\[
 q\le s,\quad |z_p|\le e(k-h_p),\qquad
 k\le 2s-\sum_p h_p(q-1).
\]
Indeed, in one run of length \(r\), the product of all the distinct maximal powers dividing that run divides \(r\). Their costs \(q-1\) sum to at most \(r-1\).

The logarithm bounds from [finite.md](finite.md) are
\[
 s-\frac{s^3}{24N^2}\le N\log L\le s.
\]
We also require the two rational conditions from [the trace proof](trace.md), including its intermediate growth inequality. Write \(t=(L-1)/(L+1)\).
\[
 0<\frac{N^2(L-1)^2}{L}-s^2<\frac1{12},\qquad
 2N(3t+t^3)\le3s.
\]
The trace condition uniquely fixes \(s\) given \(L\).

## Two exhaustive enumerations of candidate multipliers

Both enumerators use a run cap \(K=12\) at this stage. For each \(B\) they trial-divide the two consecutive numbers, remove impossible cases using the maximum prime power and the total cost, and assign half-widths \(a_p=e(K-h_p)\) to the exponent intervals. Every integer in each interval, including zero, is allowed.

Let \(S\) be a power of two, and let weights \(w_p\) approximate \(S\log p\) from below. Write \(T=\sum_p z_p w_p\) and let \(\eta\) bound the total absolute rounding error. Since \(\eta N<S/4\) and \(s\ge1\), the logarithm bounds force
\[
 1\le T\le W=\lfloor S/B\rfloor+\eta+1.
\]
Also \(NT\) is within the interval
\[
 [Ss-S/(24B)-N\eta,\ Ss+N\eta].
\]
Here \(s^3/N^2<1/B\). Thus reject any low residue \(NT\bmod S\) strictly between \(N\eta\) and \(S-\lfloor S/(24B)\rfloor-1-N\eta\). Products taken modulo \(2^{64}\) retain precisely these low bits.

### CPU

[Meet.cs](Meet.cs) with [its driver](meet.py) uses \(S=2^{53}\) and \(\eta=\sum a_p\). To certify log floors, split off powers of two and sum the 35 odd atanh terms through degree 69 at scale \(2^{96}\), flooring each separately. The scaled tail is below one, since \(3\cdot 2^{96}/3^{71}<1\). Both ends of the resulting interval must have the same floor at the smaller scale.

Use one prime as pivot, with weight \(M>W\), and split the remaining primes into two groups. Enumerate all signed sums in the first group and all negated signed sums in the second. Sort both arrays after reduction modulo \(M\), retaining a mixed-radix index for every entry. For a first residue \(x\), sweep all second residues \(y\) in \([x-W,x)\), including the copy shifted by \(-M\) for wraparound. Any qualifying vector must appear, because \(T=x-y\) with this choice of copy. Decode both groups to recover the full sums, then solve for the unique pivot exponent and check its interval. No residue is merged with another.

Round \(NT/S\) to the nearest integer for \(s\), which is unique by the bounds above. Recheck the tighter log window using the actual \(s\), the range and exponent conditions, and the trace inequality using arbitrary-precision integers. The C# code is built in checked arithmetic, except for the deliberate reduction of the low product.

### GPU

[hash_meet.py](hash_meet.py) uses \(S=2^{54}\) and \(\eta=2\sum a_p\). It uses the rational interval logarithms of [audit_sieve.py](audit_sieve.py) at scale \(10^{22}\), rounding down again at the new scale. Thus the per-log error is below 2.

Split **all** the primes into two groups. This time keep the full signed sums \(x\) of the first group in a hash table. For a negated right sum \(y\), match all \(x\in(y,y+W]\). Choose a power of two \(H>W\). The interval meets at most two buckets of width \(H\), the ones containing its two endpoints. The bucket index takes selected bits above the low \(\log_2 H\) bits of the unsigned representation of a signed sum. For negative values these are equal to the corresponding low bits of the signed floor after division by \(H\) whenever the table period divides \(2^{64}/H\). Even if the unsigned representation wraps at zero, querying the two actual endpoint keys still covers the interval, since a bucket boundary lies at zero. All collisions are stored, including equal sums, and each entry is range-tested before the low-product test.

The two kernels run successively with a barrier between table construction and queries. The program checks that the signed sums plus window fit 64 bits. Per-batch table limits are 8 million entries on the left and 160 million on the right. Dimensions, index widths, launch tile counts and memory capacities are checked before launch. A 64-bit counter checks for output overflow. The test controls include 41 raw matches compared with a direct double loop in relaxed windows and recovery of the 230/201 candidate in the strict window. For every survivor, recompute the weight sum and the low-product test in Python, take \(s\) by integer square root of \(\lfloor N^2(L-1)^2/L\rfloor\), and check the exact trace, subtotal and length intervals.

The last [integer verifier](verify_meet.py) tests both output lists, recomputes the bounds from their exponents and applies the rational growth bound. For this run the enumerators each searched 80,506 nontrivial values of \(B\), accounting for 440,979,909,582,616 exponent vectors. They returned 197 rows each. Two rows differed on each side before the final growth test because the preliminary rounding allowances differ. The four discrepant rows at \(B=10,284,\ 16,730,\ 24,156,\ 66,299\) all violate the exact growth bound. After this check both sets agree on **40** rows, of which **12** admit \(k\le10\). The remaining 28 only concern the exploratory cap of twelve.

## Completing the search over words

For each surviving pair \(B,L\), enumerate every integer length from
\[
 \max\big(4,\max_{p^e\parallel N}(h_p+\lceil |z_p|/e\rceil)\big)
 \quad\hbox{to}\quad
 \min\big(10,2B+2-2s,2s-\sum h_p(q-1)\big).
\]
There are 19 such combinations. For each, choose either the forward orientation or the reversed, negated orientation with reciprocal multiplier. Both are necessary for a return. The choice is a speed optimization and one failed orientation suffices.

Use [the cut identity](recovery.md) before every next run. In [cuts.py](cuts.py) the divisors are calculated prime by prime. The independent checker in [five_cuts.py](five_cuts.py) computes them directly as
\[
 D_j=\frac{uN^j}{\gcd(uN^j,vN^{k-j-1})}.
\]
Here \(u/v\) is the multiplier in the chosen orientation. Both calculations solve the full linear congruence. Positive lengths must leave at least one addition for every later run of the same parity. Both subtotals are \(s\), and the first run from either end is at most \(s/2\) by `endpoint_bounds` in [Proof.lean](Proof.lean). At the end, equality of both coordinates to the specified multiplier is tested at the only remaining length. Any solution or incomplete search fails the verification.

For the two largest trees the independent check uses the normalized \(I_j,d_j\) recurrence on the GPU through five runs. It covers the first run by the progression from the first congruence, then all positive second runs up to their bound, then all three remaining progressions. In these two cases \(d_1\mid N\). To obtain the next normalized coordinate modulo a product of later divisors, compute its numerator modulo that product times the current divisor, then divide exactly. Thus it suffices to compute the numerator of \(I_3\) modulo \(d_3d_4d_5\), that of \(I_4\) modulo \(d_4d_5\), and that of \(I_5\) modulo \(d_5\). All other coordinates are calculated first with full precision. The kernel uses repeated doubling modulo the product for the large terms. The product is below \(2^{62}\). The Python driver checks the plain products involving \(I_2\), \(d_4d_5\), and run lengths against \(2^{64}\). The progression modulus is below \(10^9\) at every step. In extended Euclid the coefficient magnitudes are bounded by the initial modulus, so the signed products fit 64 bits. The GPU subdivides a batch if the output exceeds one million tuples. An unsplittable overflow or the per-thread iteration guard fails the run.

All five-run survivors are checked against the original recurrence and divisors in Python, then continued with unbounded integers. The direct CPU enumeration from the first run and the independent calculation agree on these counts.

| \(B\) | \(s\) | \(k\) | Direction | After 5 | After 6 | After 7 |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 7644 | 5302 | 10 | Reversed, negated | 5,959,229 | 58 | 0 |
| 30855 | 21067 | 10 | Forward | 587,961 | 1 | 0 |

The final [verification rows](verified-12-220-100000-10-gpu.jsonl) comprise one case with seven runs, two with eight, four with nine, and twelve with ten. For the two GPU rows zeros before depth five indicate that these counters are not collected. The other rows start at the root. No word survives.

## Reproduction

Run each block from the project root, in a separate fresh PowerShell. All commands use the Windows environment described in [the four-run calculation](band.md). Require a successful exit and the final Completed line for each computation. The saved [CPU](meet-12-220-100000.jsonl) and [GPU](hash-12-220-100000.jsonl) files can be used directly by the last check. For a full regeneration use a fresh copy of the problem directory in the project with these output files absent and add BF_SAVE=1 for the first two commands. The scripts refuse to overwrite previous runs.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_K='12'
$env:BF_FROM='220'
$env:BF_MEET='100000'
$env:BF_SEC='600'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_K='12'
$env:BF_FROM='220'
$env:BF_HASH_MEET='100000'
$env:BF_SEC='600'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_K='12'
$env:BF_TARGET='10'
$env:BF_FROM='220'
$env:BF_VERIFY_MEET='100000'
$env:BF_SEC='300'
.\lab.cmd Run oeis-a256174
~~~

To check the last stage entirely on the CPU, use BF_STRATEGY=cpu and increase BF_SEC to 1800. The dedicated five-run GPU control uses BF_FIVE_CUTS=7644/10/-1,30855/10/1 with BF_CHUNK=125000 in a fresh shell under the same affinity limit. Earlier capped discovery files are unnecessary.
