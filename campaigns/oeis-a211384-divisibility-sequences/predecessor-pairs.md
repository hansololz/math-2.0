# When two divisors force more than one prime in a term

Write \(A\) for [A211384](problem.md). Let \(e>1,\ k\ge1\) be integers.
If \(e\) and \(ke+1\) both divide \(N\) and \(A(N)\) is a prime
power, then
\[
             \boxed{\ \exists c\mid ke+1,\qquad 1<c<k.\ }        \tag{1}
\]
In particular **every positive multiple of \(e(2e+1)\)** has a term
with at least two distinct prime factors. Another consequence is that
if \(e(4e+1)\mid N\) and \(3\nmid N\), then \(A(N)\) is not a prime
power. Neither conclusion requires a jump. They exclude possible
counterexamples to [H3](power-transfer.md), while a unit jump to a
term with several prime factors is still a separate question.

The local [Lean audit](lean-audit.md#pure_predecessor) checks the
underlying inequality on divisors, (1) and its \(k=2\) consequence
as **pure_predecessor**, **small_factor_predecessor** and
**double_neighbor**. None of them uses a numerical screen.

## Why minimality matters

For \(d\ge3\) let \(L_d\) be the LCM of \(A(b)\) over proper divisors
\(b\) of \(d\). The least-multiple rule gives
\[
              1\le A(d)-A(d-1)\le L_d.
\]
Take \(d=ke+1\). If \(A(N)=r^t\) for a prime \(r\), all the terms
at divisors of \(N\) are powers of \(r\), allowing exponent zero at 1.
As \(e<d\), this gives \(A(e)\mid A(d)\), even though
\(\gcd(e,d)=1\). Also \(e\mid d-1\), so \(A(e)\mid A(d-1)\).
The gap is therefore at least \(A(e)\).

But \(L_d\) is just the **largest** of the proper divisor terms,
since they are powers of the same prime. Some proper divisor \(b\)
of \(d\) has \(A(b)\ge A(e)\), hence \(b\ge e\). Equality would
imply \(e\mid d\), so \(b>e\). Now \(d=bc\) with \(c\ge2\).
If \(c\ge k\), then \(bc\ge ec+c\ge ek+2\), a contradiction.
This proves (1). The argument also works locally if only
\(A(d)\) and \(A(e)\) are powers of the same prime.

The case \(k=1\) already follows from the prime-step obstruction
when \(d\) is prime. For composite \(d\), index divisibility and
a strictly increasing sequence alone would permit choosing a much
larger multiple at \(d\). The upper bound on the gap is essential
to this proof. In applying the result inside an index \(N\), there
is no assumption that the proper divisor \(d\) itself gives a jump.

## A test beyond pairs of primes

Take \(q=2000000323\), \(e=5000000807\) and
\(N=5qe=50000016145001303305\). Both \(q,e\) are prime, and no two
distinct prime divisors \(p<s\) of \(N\) satisfy \(p\mid s-1\).
Yet \(5q=2e+1\) is composite and (1) applies. See the
[trial division check](check_predecessor_pairs.py).
No sequence values above the checked prefix are needed.

There are many examples that avoid all small prime factors as well.
For large real \(X\), put \(L=2+\log\log X\).
There are at least a constant times \(X/(\log L)^2\) integers
\(X\le e\le 2X\) with all of the following properties.

* Both \(e\) and \(d=2e+1\) are composite.
* \(ed\) is squarefree with all prime factors greater than \(Y=L^2\).
* No primes \(p<q\) dividing \(ed\) satisfy \(p\mid q-1\).

Thus the new exclusion is not subsumed by that pairwise test even
after removing arbitrary fixed primes and repeated factors. This
comparison concerns these particular restrictions. Other tests on
the sequence may exclude the same indices.

### Counting the examples

Sieve \(e\) by excluding zero modulo 2 and both roots of \(e(2e+1)\)
at each odd prime through \(Y\). Complete periods, or direct
inclusion-exclusion with an error at most \(3^{\lfloor Y\rfloor}\),
give a main term
\[
           \frac X2\prod_{3\le p\le Y,\ p\ {\rm prime}}(1-2/p)
                  \asymp X/(\log Y)^2.
\]
For the error one can use the half-open interval \([X,2X)\) and
charge at most one per congruence. Here \(3^Y=X^{o(1)}\).
The product estimate follows from the prime reciprocal sum in
[jump-mass.md](jump-mass.md). Primes \(e\) or \(d\) cost
\(O(X/\log X)\) by the prime upper bound. Repeated prime factors
cost \(O(X/Y+\sqrt X)\) by summing \(2(X/p^2+1)\) over odd primes
\(Y<p\le\sqrt{4X+1}\), since the two factors are coprime.

It remains to count unwanted pairs \(p<q\), with \(p\mid q-1\).
For any such pair on the remaining candidates, \(pq\le 6X\)
for sufficiently large \(X\). This is immediate if they divide
the same factor. For the two other cases the following details
allow the rounding errors in a CRT count to be absorbed.

* If \(p\mid e,\ q\mid d\), write \(d=qb\). Then \(b\equiv1\bmod p\)
  and \(b>1\) since \(d\) is composite. Thus \(b\ge p+1\).
* If \(p\mid d,\ q\mid e\), write \(e=qb\). Then
  \(2b\equiv-1\bmod p\), so \(p\le2b+1\) and \(pq\le2e+q\le6X\).

For each assignment there is one class modulo \(pq\), hence
\(O(X/(pq))\) integers. For a fixed \(p\), primes \(q\le p^2\)
with \(q\equiv1\bmod p\) have reciprocal mass \(O(\log p/p)\)
by the harmonic sum on \(q=1+jp\). Above \(p^2\) through \(6X\)
their mass is \(O(L/p)\) by the one-class progression argument
in the [collision estimate](jump-mass.md#a-bound-for-collisions-of-two-residues).
Summing over \(p>Y\), even over all integers for the last bound,
the unwanted count is at most
\[
         O\left(X\sum_{m>Y}\frac{\log m+L}{m^2}\right)
             =O\left(X\frac{\log Y+L}{Y}\right)
             =o(X/(\log Y)^2).
\]
This proves the claimed lower bound. The asymptotic comparison
is informal and independent of the finite screen. The estimate is
in terms of \(e\), with \(N=e(2e+1)\) of order \(X^2\).
