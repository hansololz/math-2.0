# Effective growth from several progressions

The [running maximum argument](ap-record.md) strengthens the
first estimate below and gives updated exponent differences.

For [A211384](problem.md), the two inequalities below hold for integer
\(x\ge1\,200\,000\,000\).
\[
\begin{aligned}
 A(2\lfloor1.118x\rfloor)&\ge27721\,A(x),\\
 A(2\lfloor1.300x\rfloor)&\ge36001\,A(x).
\end{aligned}
\]
There is no upper limit on \(x\). These estimates use finite prime
counts and a published explicit bound for larger arguments.

## Application to prime-power terms

Suppose primes \(p<q\) divide \(n\), and \(A(n)=r^t\) for a prime
\(r\). Both \(A(p),A(q)\) must be powers of \(r\). Write \(A(q)=r^j\).
The [prime screen](power-transfer.md#updated-numerical-bounds) and the
small cases there give \(q>1\,200\,000\,000\). Use \(n\ge pq\),
iterate one of the two inequalities from \(x=q\) and compare the
multiplier with consecutive powers of \(r\).

| \(p\) | \(r\) | Index factor per step | Steps | Minimum \(r^{t-j}\) from growth | Minimum \(t-j\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 7 | 2.236 | 2 | 768453841 | 11 |
| 7 | 13 | 2.600 | 2 | 1296072001 | 9 |
| 13 | 5 | 2.236 | 3 | 21302308926361 | 20 |
| 17 | 73 | 2.236 | 3 | 21302308926361 | 8 |
| 19 | 11 | 2.600 | 3 | 46659888108001 | 14 |

For example \(2.236^2=4.999696<5\), and \(27721^2>7^{10}\).
The inequalities hold even in the absence of a unit jump. They do
not settle whether a simultaneous identity can occur.

For a general cofactor there is also a simple uniform bound. For
integers \(y\ge x\ge1\,200\,000\,000\),
\[
 \frac{A(y)}{A(x)}>\frac{1}{27721}\left(\frac yx\right)^{12.71}.
\]
Take \(k=\lfloor\log(y/x)/\log(2.236)\rfloor\). The \(k\) iterates
of \(z\mapsto 2\lfloor1.118z\rfloor\) from \(x\) end at most at
\(2.236^kx\le y\). Therefore the ratio is at least \(27721^k\).
Use \(y/x<2.236^{k+1}\) and the integer comparison
\(2236^{1271}<1000^{1271}\cdot27721^{100}\) to conclude.
In particular the [multiplier](multipliers.md) satisfies
\(U(m,q)>m^{12.71}/27721\) for \(q\) in this range.
This bound has a specified threshold and constant. The
[asymptotic growth theorem](acceleration.md) concerns arbitrarily
high powers of a single index.

## Allow a different divisor pair at each prime

Take \((s,H)=(1.118,27721)\) or \((1.300,36001)\), respectively.
For the given \(x\), it suffices to have \(H\) **distinct primes**
\(x<t\le sx\), each with a pair \(d,e\) such that
\[
 d\mid 2t-2,\qquad e\mid 2t-1,\qquad
 G=\gcd(A(d),A(e))\ge H-1.
\]
In fact \(A(2t-2)\) and \(A(2t-1)\) are increasing multiples of
\(G\), so the increase to \(A(2t)\) is at least \(H\). Write
\(A(2t)=uA(t)\), \(A(2t-2)=vA(t-1)\). If the conclusion fails,
\(u<H\) by monotonicity. The increase equals
\((u-v)A(t-1)+u\), since \(t\) is an odd prime. Hence \(u>v\),
giving an increase of at least \(A(t)\ge A(x)\).
Summing over these primes gives a contradiction since the step
intervals have disjoint interiors. This extends the earlier
[single progression](ap-growth.md).
The local Lean statement **progression_union** takes the finite
set and its divisibility properties as hypotheses. The computations
and analytic prime estimates below are outside Lean.

## Primes for all sufficiently large arguments

The following fixed pairs work for \(x\ge10^{32}\). Each prime
\(t\equiv b\bmod Q\) supplies both divisibilities.

| \(s\) | \(d\) | \(e\) | \(A(d)\) | \(A(e)\) | \(Q\) | \(b\) | \(\varphi(Q)\) | \(c\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.118 | 190 | 99 | 914760 | 27720 | 9405 | 5891 | 4320 | 0.000884 |
| 1.300 | 104 | 315 | 36000 | 29484000 | 16380 | 5513 | 3456 | 0.002372 |

Use Bennett, Martin, O'Bryant and Rechnitzer,
[Theorem 1.2 and (1.11)](https://arxiv.org/pdf/1802.00085#page=5)
and their [table of constants](https://nt.math.ubc.ca/BeMaObRe/c-psi-theta-pi/c_all_rounded.txt)
(accessed 2026-12-17 UTC). In the column for \(\theta\) the entries
are 0.0008833 and 0.0023719. We round up as shown. Both moduli
are at most \(10^5\), so the following holds for both reduced
residues at \(z\ge8\cdot10^9\).
\[
  \left|\theta(z;Q,b)-\frac z{\varphi(Q)}\right|
        \le c\frac z{\log z}.
\]
Subtract lower and upper estimates at \(sx\) and \(x\), respectively.
Divide by the largest possible weight \(\log(sx)\). With
\(X_0=10^{32}\), one has \(\log X_0>73\), \(\log(sX_0)<75\),
and \(x/\log(sx)\) is increasing. Thus a lower bound on the count is
\[
 \frac{X_0}{75}\left(\frac{s-1}{\varphi(Q)}-\frac{(1+s)c}{73}\right).
\]
Both bounds exceed \(10^{24}\).
[ap_bounds.py](ap_bounds.py) checks the inequalities by rational
arithmetic and the series bounds \(2.718<\exp(1)<2.719\).

## Covering a finite interval

Partition the integer arguments into intervals \([L,U]\) with
successive starts exactly one past the previous endpoint. Every
certified prime in
\[
                         U<t\le sL
\]
works simultaneously for all \(x\) in its interval. No estimate
of primes missed by the searches is needed.

### From \(1.2\cdot10^9\) through \(10^{13}\)

[ap_small.py](ap_small.py) uses pairs with \(d\) even, \(e\)
odd, \(\gcd(d,e)=1\) and \(G\ge H-1\), selected from the first
2,000 terms computed by the literal recurrence. To find a class,
solve \(t=1\bmod (d/2)\) and \(2t=1\bmod e\), and impose oddness.
Use only an initial segment of each class in the common interval.
The search counts a union of sets of primes, removing duplicates.
Dropping a class or stopping after reaching the target can only
reduce the supply.

For a progression \(f+ki,\ 0\le i<N\) with coprime \(f,k\),
each candidate divisor \(m\) through the square root of the last
term either shares a prime with \(k\) and divides no term, or
excludes just the class \(i=-f/k\bmod m\). All terms exceed that
square root. The [GPU check](ap_small.cu) marks multiples of every
integer from 2 through the limit. The CPU check sieves only by
primes. The counts and hashes of the sorted sets of distinct
primes agree on every interval.

| Scale | Intervals | Smallest count | Required |
| --- | ---: | ---: | ---: |
| [1.118](ap-small.csv) | 167 | 27731 | 27721 |
| [1.300](ap-small-wide.csv) | 65 | 36077 | 36001 |

### From \(10^{13}\) through \(10^{32}\)

Use the same two fixed pairs as in the analytic part. Put
\(D=d/2\), respectively 95 and 52. [ap_large.py](ap_large.py)
chooses primes \(r>19\), checked by trial division, and candidates
\[
 t=1+Drv,\qquad Dr>\sqrt{sL},\qquad 2t\equiv1\bmod e.
\]
This \(r\) is local to the primality check. Choose \(v\) even for
95 and odd for 52. The required divisibilities are immediate.
For each retained \(t\) check
\[
 2^{t-1}\equiv1\bmod t,\qquad
 \gcd(2^{(t-1)/f}-1,t)=1\quad\text{for every prime } f\mid Dr .
\]
If \(p\) is any prime divisor of \(t\), the order of 2 modulo \(p\)
divides \(t-1\) but divides none of the displayed smaller exponents.
Thus it contains the full prime power of each \(f\) in \(t-1\),
including at least \(2^2\) in the case \(D=52\). It follows that
\(Dr\mid p-1\) and \(p>\sqrt t\). This proves primality.

The Python search uses the intermediate powers \(2^v,2^{rv}\).
[check_ap_large.py](check_ap_large.py) separately sieves the
interval of auxiliary primes, solves the congruences by CRT and
uses [GMP](ap_orders.c) with each exponent evaluated directly.
The two checks compare the hash of the ordered distinct pairs
\((t,r)\), counting each \(t\) once even if it has multiple
representations. The [first ledger](ap-large.csv) has 508 intervals
and the [second](ap-large-wide.csv) has 204. The compact files
give the interval endpoints, last auxiliary prime and last witness,
and the SHA-256 of the records, encoded in 14 and 8 bytes respectively
for \(t,r\), little-endian. Reading the hashes alone does not check
the witnesses. See [reproduction instructions](reproduce.md).
