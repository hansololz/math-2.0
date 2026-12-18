# A growth bound from the running maximum of the multipliers

For [A211384](problem.md) and integer \(x\ge1\,200\,000\,000\), the bound is
\[
              A(2\lfloor1.118x\rfloor)\ge123137\,A(x).          \tag{1}
\]
The local [Lean statement](lean-audit.md) **progression_records** proves
the finite bound \(A(2y)\ge\min(H,N\exp(2/3))A(x)\) under the prime
hypotheses below. It strengthens the [earlier counting lemma](ap-union.md).
The numerical and analytic inputs supplying the primes are outside Lean.
**records_123137** verifies the specialization to the 63,293-prime
threshold and the growth factor 123,137. **seven_records** verifies
that \(A(q)=7^j\) and \(A(5q)=7^t\) imply \(j+13\le t\) given
the indicated prime sets for \(x=q\) and \(x=2\lfloor1.118q\rfloor\).

## Why fewer primes suffice

Let \(2\le x\le y\) and \(H\ge2\) be integers. Suppose there are \(N\)
distinct primes \(x<t\le y\), each admitting positive integers \(d,e\) with
\[
 d\mid 2t-2,\qquad e\mid 2t-1,\qquad
 \gcd(A(d),A(e))\ge H-1.
\]
Then
\[
          A(2y)<H A(x) \quad\Longrightarrow\quad
          N<H\exp(-2/3)<0.514H.                               \tag{2}
\]
In particular \(N=63293\) suffices when \(H=123137\).

Suppose the left side of (2) holds and \(N>0\). Write the selected
primes as \(t_1<\cdots<t_N\), and put
\[
 a_i=A(t_i),\qquad M_i=A(2t_i)=u_i a_i,\qquad
 A(2t_i-2)=v_i(a_i-1).
\]
The multipliers are positive integers by divisibility and the unit
increment at the odd prime \(t_i\). Since \(3\mid A(t_i-1)\),
we have \(a_i\equiv1\bmod3\). Also \(3\mid M_i\), so \(3\mid u_i\).
Monotonicity gives \(u_i<H\). The two terms at \(2t_i-2,2t_i-1\)
are increasing multiples of the indicated gcd. Hence
\[
 H\le M_i-A(2t_i-2)=(u_i-v_i)(a_i-1)+u_i.
\]
It follows that \(u_i>v_i\) and the increase is at least \(a_i\).
In particular \(M_i-M_{i-1}\ge a_i\) for \(i>1\).

Let \(w_i=\max_{j\le i}u_j\), and write \(w=w_N\). Call \(i\) a
record when it is first or \(w_i>w_{i-1}\). There are at most
\(w/3\) records because \(3\mid u_i\). Track \(M_i/w_i\).

* At a record it equals \(a_i\). It therefore starts at least at
  \(A(x)\) and does not decrease at any record, since
  \(M_{i-1}/w_{i-1}\le a_{i-1}<a_i\).
* Otherwise the denominator is unchanged. Since
  \(M_{i-1}\le M_i-a_i\le M_i(1-1/w)\), the tracked value
  grows by a factor of at least \(w/(w-1)\). This includes ties.

If there are \(R\) records, multiplication gives
\[
     H>w\left(\frac{w}{w-1}\right)^{N-R}.
\]
Use \(-\log(1-1/w)\ge1/w\) and \(R\le w/3\) to obtain
\[
      N<w\left(\frac13+\log(H/w)\right)\le H\exp(-2/3).
\]
The last step uses \(1+z\le\exp z\) with \(z=\log(H/w)-2/3\).
The exponential series through degree five gives
\(\exp(2/3)>1000/514\). For \(N=0\) the conclusion is immediate.

## Supplying the primes

Use \(s=1.118,\ H=123137,\ y=\lfloor sx\rfloor\). For the analytic
estimate take \(d=324,e=185\). The recurrence gives \(A(324)=36940800\),
\(A(185)=861952\) with gcd \(123136\). Any odd prime
\(t\equiv14338\bmod14985\) satisfies \(t\equiv29323\bmod29970\),
giving \(162\mid t-1\) and \(185\mid2t-1\).

For \(x\ge X_0=10^{165}\), apply Bennett, Martin, O'Bryant and Rechnitzer,
[Theorem 1.2 and (1.11)](https://arxiv.org/pdf/1802.00085#page=5)
and the [authors' table](https://nt.math.ubc.ca/BeMaObRe/c-psi-theta-pi/c_all_rounded.txt)
(rechecked 2026-12-17 UTC). For this reduced class, the sum of
\(\log t\) over primes through \(z\) differs from \(z/7776\)
by at most \(0.0027033 z/\log z\) for \(z\ge8\cdot10^9\).
As \(379<\log X_0<\log(sX_0)<381\) and \(x/\log(sx)\) is
increasing here, subtracting endpoint estimates gives the lower count
\[
 \frac{X_0}{381}
 \left(\frac{0.118}{7776}-\frac{2.118\cdot0.0027033}{379}\right)
 >10^{155}.
\]

For each finite interval \([L,U]\) the primes are distinct within that
interval and satisfy \(U<t\le sL\). This suffices simultaneously for
all integer \(x\in[L,U]\). The intervals have no gaps.

* From \(1.2\cdot10^9\) through \(10^{13}\) use the
  [earlier union of classes](ap-union.md#covering-a-finite-interval)
  with \(d,e\le2000,\ de\le1000000\), testing the larger gcd threshold.
  The GPU sieve and CPU prime sieve agreed on the count and digest
  for each of [193 intervals](ap-small-higher.csv). The minimum was 63293.
* For \(10^{13}\le L<10^{21}\), use \(d=512,e=495\) with gcd of the
  two terms \(181440\). Require \(495\mid2t-1\) and \(256r\mid t-1\)
  with \(r>7\) prime and \((256r)^2>t\). Test
  \[
          3^{(t-1)/2}\equiv-1\bmod t,\qquad
          \gcd(3^{(t-1)/r}-1,t)=1.
  \]
* From \(10^{21}\) through \(10^{165}\) use \(d=4096,e=315\) with gcd
  of the two terms \(453600\). Require \(315\mid2t-1\) and the
  largest power of two dividing \(t-1\) to exceed \(\sqrt t>2048\).
  Use just the first test.

Indeed for every prime \(p\mid t\) the order of 3 modulo \(p\)
divides \(t-1\) and contains its entire power of two, since \(t\)
is odd and the order does not divide \((t-1)/2\). In the case with
\(r\) the same reasoning supplies the factor \(r\). Consequently
\(p-1>\sqrt t\) in both cases, proving primality.

[ap_record.py](ap_record.py) searches the first 214 large intervals
with [GMP](ap_proth.c) and the remaining 3029 using a
[CUDA filter](ap_proth.cu). [check_record.py](check_record.py) checks
all 205,259,199 certificates. It uses trial division for the auxiliary
primes and Python modular exponentiation in the first part. In the
second part it uses GMP to evaluate every power directly. It also
checks strict ordering, the common interval, the divisibilities and
the size of the order factor. [The ledger](ap-higher.csv) contains the
endpoints and SHA-256 of each list of 63293 sorted pairs \((t,r)\).
Encode \(t\) in 12 or 72 little-endian bytes in the two parts, followed
by four bytes for \(r\), using \(r=1\) in the second part. The hashes
permit comparison after [reconstruction](reproduce.md). Checking the
file structure alone does not verify primality.

An additional [Python control](sample_record.py) rehashed all
14,787,017,004 bytes and independently checked the order conditions
at 110,249 sample positions. These include the first and last
entry of each list and positions derived from its SHA-256 digest.

## Exponent consequences

If primes \(p<q\) divide \(n\) and \(A(n)=r^t\) for a prime \(r\),
write \(A(q)=r^j\). The [prime screen](power-transfer.md#updated-numerical-bounds)
ensures \(q>1.2\cdot10^9\) in these cases. Since \(n\ge pq\),
iterate (1) from \(q\) as long as \(2.236^b\le p\). Then
\(r^{t-j}\ge123137^b\), even without a unit jump.

| \(p\) | \(r\) | \(b\) | Minimum \(t-j\) |
|---:|---:|---:|---:|
| 5 | 7 | 2 | 13 |
| 7 | 13 | 2 | 10 |
| 13 | 5 | 3 | 22 |
| 17 | 73 | 3 | 9 |
| 19 | 11 | 3 | 15 |

For example \(2.236^2<5\) and \(123137^2=15162720769>7^{12}\).
For integers \(z\ge x\ge1.2\cdot10^9\),
\[
              \frac{A(z)}{A(x)}>\frac{(z/x)^{14.56}}{123137}.
\]
Take \(b=\lfloor\log(z/x)/\log(2.236)\rfloor\), so the ratio is at
least \(123137^b\). Use \(z/x<2.236^{b+1}\) and
\(2236^{1456}<1000^{1456}\cdot123137^{100}\).
[check_record.py](check_record.py) checks the rational comparisons.
These bounds still permit isolated examples of the simultaneous
prime-power identities.
