# Exponent increases at a multiple of a prime

See also the [first explicit estimates](ap-growth.md) and the
[running maximum bound](ap-record.md). With prime counts and
the extended prime-index screen the minimum increases for
5 and 7 become 13 and 10 respectively. The proof for 5 below uses
neither of those external inputs.

Write \(A\) for [A211384](problem.md). In the [equivalent H3 problem](power-transfer.md)
a putative counterexample at \(pq\), for odd primes \(p<q\), would have
\[
                  A(p)=r^i,\quad A(q)=r^j,\quad A(pq)=r^t
\]
for a prime \(r\) and \(0<i<j<t\). We prove the following restrictions.

* In general \(t\ge i+j\).
* For \(p=5\) or \(p=7\), \(i=1\) and **\(t\ge j+2\)**.
  The case 5 needs no finite screen. The case 7 below uses an
  explicit prime interval theorem and the prime-index screen.

None of the inequalities assumes a jump at \(pq\). Larger exponents
remain possible under these tests.

See also [a version for arbitrary composite divisors](reduced-product.md),
which multiplies by the numerator after reducing the ratio to the
preceding term. Its list version permits repeated factors.

## Product inequality

For \(m>0,\ q\ge2\) with \(A(q)=A(q-1)+1\), suppose
\(\gcd(A(m),A(q-1))=1\). Then
\[
             A(mq)\ge A(m)A(q).
\]
Indeed \(A(m(q-1))\) is divisible by \(A(m) A(q-1)\), and
\(A(mq)\) is a strictly larger multiple of \(A(m)\). Equality forces
\(A(m(q-1))=A(m)A(q-1)\).

If \(q\) is an odd prime and \(A(mq)\) is a prime power, then \(A(m)\)
and \(A(q)>1\) both divide that power. Thus each prime factor of
\(A(m)\) divides \(A(q)\), giving the needed coprimality automatically.
This proves the first restriction. By iterating at odd primes one also
has \(A(n)\ge\prod_{q^e\parallel n} A(q)^e\) whenever \(n\) is odd
and \(A(n)\) is a prime power. Each intermediate term with index
greater than 1 is a nontrivial divisor of \(A(n)\).

## The case of 5

Let \(q\ge5\) be prime, \(s=A(q)\), and suppose \(7\mid s\).
Then \(A(5q)\ge 8s\).

Since \(A(5)=7\) is coprime to \(s-1\), the product inequality gives
\(A(5q)\ge7s\). As \(s\mid A(5q)\) the only case to exclude is equality.
Assume it. Then \(A(5q-5)=7s-7\).
Also \(A(2q)\ge3s\) because \(3=A(2)\mid s-1\).

At either of the even indices \(d=5q-3,5q-1\), we have
\(A(d/2)\ge A(2q)\ge3s\). The ratio \(A(d)/A(d/2)\) is an
integer strictly between 1 and 3. Hence \(A(d)\) is even, and it
is divisible by 3 since \(d\) is even. The open interval
\((7s-7,7s)\) contains only six consecutive integers, so it cannot
contain two distinct multiples of 6. This proves the bound.

Consequently \(s=7^j,\ A(5q)=7^t\) imply \(t\ge j+2\).
If the proposed value \(A(5q-1)+1\) is \(7^t\) with \(t\le j+1\),
the cofactor conclusion of H3 follows. For \(t=j+1\), the two
cofactor divisibilities themselves would hold, so the proposed
predecessor equality is impossible.

These arguments are formalized in [Proof.lean](Proof.lean) as
**product_at_jump**, **power_product**, **five_growth**, **five_exponent**
and **five_cofactor**. The [list version](lean-audit.md#reduced_list) now gives the iteration after clearing gcds.

## At least eighteen times the term

For every \(n\ge200000000\),
\[
                        A(5n)\ge18 A(n).                         \tag{1}
\]
The key point is that on a suitable short interval, quadrupling the
index multiplies its value by a multiple of 6, while two doublings
multiply it by a multiple of 9. Here is how to force those two
constraints at the same time.

Put \(x=\lfloor n/6600\rfloor+1\). Then \(n\le6600x\) and
\(32884x\le5n\). Suppose (1) fails. Set \(B=A(n)\) and
\(f(j)=\sum_{c=0}^4 A(cjx)\) with \(A(0)=0\).
Since \(4\cdot8221=32884\),
\[
                 18 f(8221)\le 5\cdot18^2 B < 1621 B .
\]
Thus for some \(6600\le j\le8220\), \(18(f(j+1)-f(j))<B\).
On moving from \(y=jx\) to \(y+x\), each of the terms at indices
\(y,2y,4y\) increases by less than \(B/18\).

Consider the ratios \(A(ku)/A(u)\) on the following integer intervals.

| \(k\) | Range for \(u\) |
| ---: | --- |
| 2 | \([y,y+x]\) |
| 2 | \([2y,2(y+x)]\) |
| 4 | \([y,y+x]\) |

Each ratio is a positive integer at most 18. It cannot increase
since its numerator increases by less than \(B\), while its
denominator starts at least at \(B\). If it decreases by at least
one, the increase in the denominator, multiplied by the final ratio,
must be at least \(B\) to keep the numerator from decreasing. That
is impossible too. Thus each ratio is constant on its interval.

Each interval contains an odd prime and its predecessor. In fact
[Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8)
gives a prime in \((m,m+m/(25\log^2 m)]\) for \(m\ge200000000\).
Since \(\log m>19\), the increment is at most \(m/8220\).
Taking \(m=djx\) for \(d=1,2\) gives an increment at most \(dx\).
At this prime and its predecessor, subtract the two numerator
values. Each is a multiple of \(A(k)\) and the denominator
increases by 1. The constant ratio must therefore be divisible by
\(A(k)\).

Now \(A(2)=3\) and \(A(4)=6\). It follows that \(A(4y)/A(y)\)
is divisible by both \(3^2\) and 6. This gives \(A(4y)\ge18B\),
a contradiction. The [acceleration proof](acceleration.md) supplied
the variation and prime-step lemmas.

In [Proof.lean](Proof.lean), **four_scale** proves the implication
from primes in these intervals. **growth_eighteen** proves the
eventual inequality unconditionally using the prime number theorem
in Mathlib. **finite_eighteen** gives the particular threshold above
under the displayed prime interval assumption. Dusart's estimate
is an external input for the explicit threshold.

For \(p=7\), \(A(p)=13\), so \(r=13,\ i=1,\ j\ge2\). The [finite
prime screen](power-transfer.md) forces \(q>200000000\) since
\(A(q)=13^j\) and \(A(q)>13\) (the primes up to 19 are checked
separately). Thus \(A(7q)>A(5q)\ge18 A(q)>13 A(q)\), as needed.
This last application has computational premises.
