# A growth bound from common divisors at adjacent indices

For \(x\ge1\,200\,000\,000\), the [later calculations](ap-union.md)
give stronger exponent restrictions using several progressions.
This page records the earlier estimate starting at 500 million.

For [A211384](problem.md) and every integer \(x\ge500\,000\,000\),
\[
 A(2\lfloor1.117x\rfloor)\ge2521 A(x),\qquad
 A(5x)\ge6\,355\,441 A(x).
\]
The second inequality follows by applying the first twice, since
\(2.234^2=4.990756<5\). The proof below uses an explicit prime
distribution result and a finite computation. No extrapolation of the
sequence values is needed.

## A single forced increase

Consider a prime \(t\equiv545\pmod{3168}\). The indices \(2t-2\)
and \(2t-1\) are multiples of 64 and 99 respectively. The recurrence
gives \(A(64)=5040\) and \(A(99)=27720\). Thus two consecutive terms
are strictly increasing multiples of 2520. It follows that
\[
 A(2t)-A(2t-2)\ge2521.
\]
Write \(A(2t)=uA(t)\) and \(A(2t-2)=vA(t-1)\) with integer
multipliers. The increase is \((u-v)A(t-1)+u\), since \(t\) is an
odd prime. If \(u<2521\), necessarily \(u>v\) and the increase is
at least \(A(t)\).

Let \(2\le x\le y\). If \(A(2y)<2521A(x)\), every such prime
in \((x,y]\) has \(u<2521\) and contributes at least \(A(x)\).
The intervals from \(2t-2\) to \(2t\) have disjoint interiors. With
\(P(x,y)\) the count of those primes, this proves
\[
             A(2y)\ge\min\{2521,P(x,y)\}\,A(x).
\]

## Supplying the primes

We need \(P(x,\lfloor1.117x\rfloor)\ge2521\). Here and below
the decimals in the inequalities are exact rationals.

For \(x\ge8\cdot10^9\) use
[Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2 and (1.10)–(1.11)](https://arxiv.org/pdf/1802.00085#page=5)
(accessed 2026-12-16 UTC). For this reduced residue and modulus the
sum of \(\log t\) over primes \(t\le z\) in the progression differs
from \(z/960\) by less than \(z/(840\log z)\) for
\(z\ge8\cdot10^9\). Indeed \(\varphi(3168)=960\). Apply this at
\(x\) and \(1.117x\), then divide the difference bound by the
largest possible weight. This gives the lower bound
\[
 \frac{x}{\log(1.117x)}
 \left(\frac{0.117}{960}-\frac{2.117}{840\cdot22.5}\right)>3288.
\]
Here \(\log(8\cdot10^9)>22.5,\ \log(8.936\cdot10^9)<24\) follow
from \(2.7<e<2.72\), and \(x/\log(1.117x)\) is increasing throughout
this range. The factorial series for \(e\) through \(1/4!\) gives
the lower bound, with a remaining tail at most \((1/120)(6/5)\)
for the upper bound.

For the inclusive range from \(500\,000\,000\) to \(8\cdot10^9\),
[ap_growth.py](ap_growth.py) performed two checks.

* A sieve of \(545+3168j\) up to \(8\,936\,000\,000\), starting
  strictly above the lower endpoint, found 398502 primes. Checking
  the initial point and every departure of a prime from the left end
  gave a minimum count of 3008 at \(x=501168641\). Between events
  the count can only increase.
* Treat those primes solely as candidate witnesses. Generate all primes
  through \(\lfloor\sqrt{8\,936\,000\,000}\rfloor\) by trial division,
  then check each candidate for coprimality to their product, its
  residue and strict ordering. Cover the integer range by 556 closed
  intervals \([L,U]\) with \(U=\min(L+\lfloor L/200\rfloor,8\cdot10^9)\).
  The minimum number of certified primes in \((U,1.117L]\) was 2880.
  All of them work for every \(x\) in their interval. This lower
  bound is valid even if the first sieve misses primes.

## Exponent restrictions

In the [mixed-index prime-power question](power-transfer.md), let
\(p<q\) be prime divisors of the index \(n\), with
\(A(p)=r^i,\ A(q)=r^j,\ A(n)=r^t\) for prime \(r\). Then \(j>i\ge1\).
The [small cases and prime screen](power-transfer.md#the-two-finite-hypotheses)
through 537 million give \(q>500\,000\,000\). These are computational
premises separate from the prime counts above. Applying the growth
bound and \(n\ge pq\) yields the following restrictions even without
a unit jump.

| \(p\) | \(r\) | Minimum \(t-j\) | Calculation |
| --- | --- | --- | --- |
| 5 | 7 | 9 | \(7^8=5764801<2521^2\) |
| 7 | 13 | 7 | \(13^6=4826809<2521^2\) |
| 13 | 5 | 15 | \(5^{14}=6103515625<2521^3\) |
| 17 | 73 | 6 | \(73^5=2073071593<2521^3\) |
| 19 | 11 | 10 | \(11^9=2357947691<2521^3\) |

The last three rows use three iterations, since \(2.234^3<13\).
In general one may take any number \(b\) of iterations with
\(2.234^b\le n/q\) and require \(r^{t-j}\ge2521^b\).
These lower bounds leave larger exponents open.

## Scope in Lean

In [Proof.lean](Proof.lean), **progression_growth** gives the bound
in terms of the actual finite count. **progression_five** and
**progression_exponent** take an explicit hypothesis supplying the
primes from the input onward. The analytic estimate, the finite sieve,
the prime-index screen and the three-iteration applications above
are outside these formal statements.
