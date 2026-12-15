# Eleven runs through B = 100,000

**Informal computational proof.** For \(1\le B\le100,000\), every word returning in fewer than \(2(B+1)\) moves at \(N=B(B+1)\), if one exists, has at least twelve positive runs after normalization. Thus the same lower bound holds on the number of addition blocks before cancelling redundant inversions. The all-length question remains open.

Use [the ten-run proof](bounded.md), including the two independent multiplier enumerations through cap 12. After the exact growth condition there are 40 rows, of which 21 admit length 11. The all-length result through 219 covers the range below the start of these enumerations. We test exactly \(k=11\) here. The case \(B=30,855\) fails the [run count bound](suffix.md) since \(E_{\max}=12,426,914,515\) and \(s=21,067\). The length-dependent growth bound in [the trace notes](trace.md) gives a separate exclusion of this same row.

## Testing the remaining 20 candidates

Use a direction \(\sigma=+1\) for chronological order and \(\sigma=-1\) for reversed order with negated run sizes. The target is \(L^\sigma\). Set
\[
 W_0=1,\quad W_1=N+\sigma r_1,\quad
 W_j=N^2W_{j-2}+\sigma r_j W_{j-1}.
\]
By [the cut identity](recovery.md) the necessary divisors are
\[
 D_j=\prod_{p^e\parallel N}p^{\max(0,\sigma z_p+(2j+1-k)e)},\qquad D_j\mid W_j.
\]
The first digit is at most \(\lfloor s/2\rfloor\). At each digit the remaining total in its color must cover at least one per future run of that color. At the last two digits require both parity sums to equal \(s\). Test the original target exactly on any complete survivor.

Seventeen cases are small enough to solve these linear congruences directly with Python integers in [cuts.py](cuts.py) and [depth.py](depth.py). Three have a larger prefix search. Here are their counts after the stated depth, after one more run and after two more runs. The third case takes one additional step to reach zero.

| B | s | Direction | Depth | Prefixes | One more | Two more | Three more |
| ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 7,644 | 5,302 | Reverse | 6 | 836,728 | 7 | 0 | 0 |
| 44,289 | 40,698 | Forward | 5 | 78,247 | 1 | 0 | 0 |
| 66,065 | 49,673 | Reverse | 3 | 240,828 | 1,063 | 1 | 0 |

Only at 7,644, apply the three residual inequalities in [the suffix calculation](suffix.md) at every cut through depth six. Use \(E_{\min}=33553695848,\ E_{\max}=33553698025\). The primary calculation sums signed differences of squares and cubes. The other calculates the prefix integrals using counts of pairs and triples. Both use the same reversal-invariant estimates, without the additional within-run variance bound.

## Two arithmetic checks of the larger rows

The two calculations generate initial segments on the GPU, then recheck all emitted digits and divisibilities using Python integers and continue on the CPU. The GPU checks work as follows.

1. [depth.py](depth.py) uses the normalized recurrence \(I_j=W_j/D_j\) from [recovery.md](recovery.md). At depth \(t\) it keeps terms modulo \(d_j\cdots d_t\) before division by \(d_j=D_j/D_{j-1}\), as in the earlier [five-cut proof](bounded.md). At 7,644, [tail_depth.py](tail_depth.py) separates the last divisor \(d_6=48400 Q\), \(Q=405769=7^4\cdot13^2\). The six increments with the complementary factor removed are \(1,1,968,1936,48400,48400\). Since \(Q\mid N^2\) and is coprime to their product, also requiring \(Q\mid (N-r_1)r_2r_3r_4r_5r_6\) is equivalent to the full sixth cut. This uses the original recurrence modulo \(Q\). The normalized product from the third increment remains below \(2^{62}\). The code checks the quotient and remainder for the first two coordinates separately and uses modular doubling where a product could exceed 64 bits.

2. [channels.py](channels.py) instead keeps \(W_i\) modulo every prime power \(M=p^{v_p(D_t)}\) separately. If \(m=p^{v_p(D_{j-1})}\) and \(u=p^{v_p(d_j)}\), both coefficients of the next digit equation are divisible by \(m\). This follows from the preceding cuts since \(d_{j-1}\mid N^2\). Reduce each coefficient modulo \(mu\), divide by \(m\), and solve \(xr+y=0\bmod u\). Start with \(r=c+da\), initially \(c=0,d=1\). Solve \(xd a=-(xc+y)\bmod u\) by the extended Euclidean algorithm. If soluble, update to the unique resulting progression in \(r\), with the least nonnegative residue and the new period. Repeat for the next prime. A zero residue starts at the period since digits must be positive. The first digit is taken on its exact progression and all second digits up to their bound are tested. This method avoids division by any residue that might fail to be a unit.

For the second calculation the code checks \(M<2^{60}\), uses repeated doubling for any large modular product and keeps the raw recurrence additions below \(3M\). For each progression intersection the new factor \(u<2^{31}\). Extended Euclidean coefficients are bounded in magnitude by \(u\), so the products in the signed solve fit in 64 bits. Products with the accumulated period are separately bounded in the code. For the path tests, \(|a|\le 2s^2\) because the mandatory completion may be followed by an equal amount of each color at height zero in the continuous relaxation. Equivalently the mandatory crossing contribution can be completed by a symmetric excursion of zero area. Also \(0\le e\le 2s^3\) by the same completion and the nonnegative triple count. The squares and energy products fit signed 64 bits for the 7,644 case.

## Work subdivision and controls

The GPU checks cover all first and second digits in rectangular batches, including the first progression when its period exceeds one. At 7,644 [reschedule.py](reschedule.py) assigns lanes to the third progression. If a thread hits its work limit, the kernel flags that input pair. All outputs for the flagged pair are discarded, and its **entire** search is repeated with additional indices splitting the third, fourth and fifth progressions. For a given progression, offsets \(0,\ldots,h-1\) with stride \(h\) cover every possible index exactly once. If any output buffer fills, a flag forces subdivision of the input or aborts. A separate flag survives even a wrap of the atomic output counter. A failure to finish any retry or a time limit invalidates the run.

The first 208 starting lengths at 7,644 gave 27,719 words at depth six and zero at seven, including one six-digit word on the direct control rectangle \(r_1\le2,\ r_2\le500\). The remaining 209 through 2,651 gave 809,009 and 7. Each calculation agrees on these counts. For the first range [channels.py](channels.py) used its own retry method. For the second, both kernels used the same batch scheduler, with different lane counts and batch sizes. All seven continuations died at the eighth cut. None of these finite enumerations is formalized in Lean.

## Reproduction

Start from the two saved multiplier lists identified in [bounded.md](bounded.md). Use the project root and the same environment as in that file. A fresh PowerShell per run avoids carrying filters into later tests. For a complete prime-based check, use the following three blocks. Inspect each exit status and require the final Completed line with the specified coverage.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CHANNELS='all'
$env:BF_LENGTH='11'
$env:BF_SKIP='7644'
$env:BF_SEC='360'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CHANNELS='7644/11'
$env:BF_TO='208'
$env:BF_CHUNK='100000'
$env:BF_SEC='360'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_TABLE='channels'
$env:BF_LENGTH='11'
$env:BF_FROM='209'
$env:BF_LANES='64'
$env:BF_CHUNK='200000'
$env:BF_SEC='900'
.\lab.cmd Run oeis-a256174
~~~

For the normalized cross-check use the first block with BF_DEPTH in place of BF_CHANNELS, and run the following in a fresh shell for 7,644. The original normalized calculation split the latter block into BF_TO=208 and BF_FROM=209 in separate runs.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_TABLE='tail'
$env:BF_LENGTH='11'
$env:BF_SEC='900'
.\lab.cmd Run oeis-a256174
~~~
