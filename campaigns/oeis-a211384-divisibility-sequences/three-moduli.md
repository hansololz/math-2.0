# A gap from three moduli

For [A211384](problem.md) put \(L(n)=\operatorname{lcm}_{d\mid n,\,d<n} A(d)\).
The increment is **greater than \(2^{1581}\)** at
\[
              n=83\cdot59^4=1\,005\,740\,963,
\]
the smallest initial index of the [seven odd smooth families](smooth97.md).
This uses a Lean-verified implication with computational premises.
The two adjacent moduli are coprime. Their first possible unit gap fits
inside the available upper bound on the terms. An additional modulus
at \(n-3\) can rule it out.

## Certificate

Let \(w\le v<u\) be positive integers, with \(C\mid u,\ D\mid v,\ F\mid w\).
Suppose \(v-w\le H\) and \(v\le U\). Find nonnegative integers \(k,h,s,l\)
with \(k>0\) such that
\[
                   kDF=hCD+s+lCF.                               \tag{1}
\]
For a proposed upper bound \(G\) on the gap, check
\[
                   kDFG+hCDH+sU<CDF.                             \tag{2}
\]
Then \(u-v>G\). Indeed
\[
 kDF(u-v)+hCD(v-w)+sv=kDFu-lCFv-hCDw
\]
is positive by the left side and divisible by \(CDF\) by the right
side. If \(u-v\le G\), (2) would make it strictly smaller than \(CDF\).
The coefficients of the increments and of \(v\) on the left are all
nonnegative. This avoids relying on cancellation of unknown terms.

The lemmas **three_moduli_gap** and **certified_triple** are in
[Proof.lean](Proof.lean). The second takes \(u=A(n),v=A(n-1),w=A(t)\)
and supplies the interval bounds using the maximum allowed modulus in
each interval. The numerical values are separate computational premises.

### Finding the coefficients

For coprime \(C,D\), first approximate \(CD/F\) from above to get
\(rF-h_0CD=s_0>0\) small. Take \(k_0\equiv rD^{-1}\pmod C\).
This gives the required congruence modulo \(CF\), but \(k_0\) may be
too large. For positive \(m\) up to
\[
 \left\lfloor \frac{CDF}{2(h_0CDH+s_0U)}\right\rfloor
\]
seek a small positive \(k\equiv m k_0\bmod C\).
Both approximations use the [neighbor algorithm](gap.md) with explicit
denominator limits. Take \(h=mh_0,\ s=ms_0,\ l=(kD-mr)/C\).
Check \(l\ge0\), (1) and (2) directly. Success needs only the integer
identities and inequalities, regardless of how the coefficients were found.

## Application to the smooth index

Use the factorizations
\[
\begin{aligned}
 n-1&=2\cdot502870481,\\
 n-2&=3\cdot17\cdot1289\cdot15299,\\
 n-3&=2^5\cdot5\cdot7\cdot897983 .
\end{aligned}
\]
In each case \(L(i)=\operatorname{lcm}_{p\mid i} A(i/p)\) over distinct
prime factors. Set \(C=L(n),D=L(n-1),F=L(n-3)\). Their bit lengths
are 6558, 19801 and 25110. The least positive multiple of \(C\)
that is 1 modulo \(D\) has 26359 bits. Even the full common-factor
test using every proper divisor of the two adjacent indices fails here.

We take \(t=n-3,\ b=502900000\). For the local interval use
\(L(n-2),L(n-1)\le2^{19803}\). The first follows from the cofactor
estimate below and the second from \(D\). This gives
\(v-w\le2\cdot2^{19803}\le H=2^{19805}\).
For the global interval use \(A(b)<2^{28470}\) and the same upper
bound on each modulus for \(b<i<n\). Then
\(v\le (n-b)2^{28470}<U=2^{28500}\).

### Bounding the moduli

Use the [shared cofactor estimate](gap.md#checking-all-225853158-intermediate-moduli)
with prime divisors in increasing order. Round each term's index up
to a block boundary of length 100000 for an upper bit length, and down
to a boundary for a lower bit length, using 1 bit at boundary zero.
For each cofactor \(i/p_j\) after the first, deduct the lower bit length
of \(A(i/(p_1p_j))\) minus one. If the resulting bound reaches 28470,
use the bit length minus one of the exact LCM of all
\(A(i/(p_ap_j))\) for \(a<j\) at each rank \(j\ge3\).

The largest such intersection index is \(i/10\). If it exceeds 50
million, the prime product in its denominator is 10, 14 or 15.
Thus the first 50 million terms and at most three extra operand blocks
at any one time suffice for the exact refinements. The integer
\(\lfloor(i/d-1)/100000\rfloor\) for \(d\mid i\) is the block number
of \(i\) divided by \(d\) and rounded down.

[triple_sieve.py](triple_sieve.py) and [check_gap.c](check_gap.c)
factor all **502,840,962** indices in the global interval, visiting
the refined intersections in reverse order. The maximum refined
exponent is 27536 at 998887890. [triple_support.py](triple_support.py)
instead enumerates prime supports in subintervals, using the
[earlier branch bounds](gap_bound.py) and Python integer LCMs.
The prime cutoff 41 is justified by \(41^6>n\) and five times the
upper bit length at \(n/41\) being below 28470. Each of the two
calculations hashes the list requiring refinement in each block.
An early exit after the bound falls below 28470 is allowed in the
second calculation, so its intermediate maxima can differ.

## Evidence

Both passes agree on all 5,029 block counts and hashes, with
5,431,786 indices requiring refinement. The SHA-256 of the
concatenated binary block hashes is
`769d0a6d6ebf9ce71f9e40ba336ece0f622e5898d0003f9018fdec8cc381dbab`.
The second calculation had maximum 28469 with early stopping.
The largest initial term index needed is 502,900,000, including
the endpoints used for upper bounds.

[triple.py](triple.py) produced the [integer certificate](triple.json).
[check_triple.py](check_triple.py) checked (1) and (2) with a
1582-bit \(G\ge2^{1581}\). Its longer mode also recovered the operands
directly from the checked blocks, checked the two interval ledgers
against the archived bit lengths, and recalculated the local bound.
In particular it recovered \(A((n-3)/2)\) directly where the generator
used the prime step at 502870481. See [reproduction](reproduce.md).

The subsequent [paired calculation](special_records.py) reached these
indices directly. It found a **6557-bit gap** and a 19800-bit sum
of the two preceding increments. The terms at \(n-1,n\) are coprime.
This checks the prediction above. The proof from the earlier prefix
does not require these later values. For the family \(83\cdot59^k\)
it excludes \(k=4\). See [the later tests](smooth-count.md) for
the remaining exponents.
