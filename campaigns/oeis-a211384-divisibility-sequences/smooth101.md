# Odd indices with no prime factor above 101

For [A211384](problem.md), the count of odd composite unit jumps up
to \(X\) supported on primes at most 101 satisfies
\[
              J_{101}(X)\le 0.002357659\,(\log X)^2+O(\log X).
\]
All logarithms are natural. Only \(59^i101^j\) with \(i,j\ge4\)
can contribute at quadratic order. This is an upper bound based on
finite computations. No positive lower bound on jumps is implied.
For comparison see the [97-smooth bound](smooth-count.md).

## The support reduction

If \(d\mid n,\ e\mid n-1\), any common divisor of \(A(d),A(e)\)
greater than one rules out a unit jump. This follows from divisibility
along indices. For odd \(n\) the choice \(e=2\) always works if
\(3\mid A(d)\).

The 49 rows with \(q=0\) in [pairs101.csv](pairs101.csv) certify the
following restrictions using just this test.

1. For every odd prime \(p\le101\) outside \(29,37,59,73,101\),
   some forbidden \(d\) divides \(p^{20}\).
2. For each pair of distinct primes \(p,r\) among the five, other
   than \(59,101\), some forbidden \(d\) divides \((pr)^4\).
3. For each odd prime \(p\le101\) other than 59 or 101, some
   forbidden \(d\) divides \(p(59\cdot101)^4\).

Consequently there is at most one exponent above a fixed bound
unless the index is exactly \(59^i101^j\) with \(i,j\ge4\).
All possibilities outside this family contribute \(O(\log X)\),
since the bounded exponents have only finitely many choices.

## A sieve in two exponents

Each remaining row gives \(d\mid(59\cdot101)^4\), \(z>1\) with
\(z\mid A(d),A(e)\). It therefore excludes \(59^i101^j\equiv1\bmod e\).
The ten rows with \(q=1\) have
\(59^{2520}\equiv101^{2520}\equiv1\bmod e\).
Together they leave 931392 out of \(2520^2\) pairs.
In particular the tests at \(e=3,4\) require \(i\) odd and \(j\) even.

There are 2233 more tests, grouped by 654 distinct primes \(q>7\).
Each row uses a prime \(\ell=hq+1\) with \(h\mid360\) and
\(e=\ell\) or \(2\ell\). Since the index is odd the two choices
are equivalent. Put \(w=59^i101^j\bmod\ell\).
Fermat's theorem gives \(w^{hq}=1\). Since \(\gcd(h,q)=1\),
the condition \(w=1\) is exactly the conjunction
\(w^q=1,\ w^h=1\).

* The first condition depends only on \(i,j\bmod h\), hence is
  determined by their residues modulo 2520.
* For the second condition the map
  \((i,j)\mapsto (59^h)^i(101^h)^j\bmod\ell\)
  is a homomorphism on \(\mathbb F_q^2\) with image of order \(q\).
  Indeed both generators have order dividing \(q\), at least one
  is nontrivial, and a polynomial of degree \(q\) has at most \(q\)
  roots over a field. The kernel is a line through the origin. Each
  row provides a nonzero vector \((x,y)\) in that line, normalized
  to \((1,0)\) or \((x,1)\).

Fix a surviving pair modulo 2520. For each \(q\), retain the rows with
\(w^q=1\) and count the distinct normalized directions, say \(c_q\).
Different lines meet only at the origin, so the number of residue pairs
left modulo \(q\) is \(q^2\) if \(c_q=0\) and
\[
                    q^2-1-c_q(q-1)
\]
otherwise. Divide by \(q^2\) and multiply these fractions over \(q\)
by CRT. Sum over surviving pairs modulo 2520, then divide by \(2520^2\).
The resulting fraction is at most **0.088734368**. This treats shared
primes in the periods jointly. Multiplying individual exclusion
fractions as though all rows were independent would be unsound.

The region \(i\log59+j\log101\le\log X\) in the nonnegative quadrant
is a triangle of area \((\log X)^2/(2\log59\log101)\). For the fixed
joint period \(L=2520\prod q\), complete \(L\)-by-\(L\) squares contribute
the fraction computed above. The boundary squares contain only
\(O_L(1+\log X)\) lattice points and imposing \(i,j\ge4\) changes
only a strip of similar size. This proves the stated bound using
[lower estimates for the logs](smooth-count.md). The constants in
the error term can be very large.

## A finite cutoff cannot remove the quadratic term

There are a positive proportion of exponent pairs \(i,j\ge4\) at which
**every** crossed-divisor test with
\(d\le1223853460,\ e<31314844442729\) fails.
Indeed \(59\cdot101^6-1=2P\) for the prime \(P=31314844442729\).
Take \(i\equiv1,\ j\equiv6\bmod P!\).
Every \(e<P\) dividing \(59^i101^j-1\) is coprime to 59 and 101,
so its two multiplicative orders divide \(P!\). Therefore \(e\mid2P\)
and \(e\le2\). Of the 16 possible divisors \(59^a101^b\) through
\(1223853460=59^4\cdot101-1\), none has term divisible by 3.
This gives at least the proportion \(1/(P!)^2\) for this finite
obstruction. It gives no unit jump. The exponent pair \((1,6)\)
is used only to choose the residue classes.

## Checks

* [pairs101.py](pairs101.py) generates the 2292 rows.
  [check_pairs101.py](check_pairs101.py) verifies the support
  divisibilities, primality, line directions and count. With
  `--table` it checked 2299 term residues in 44 authenticated
  blocks through 50 million. The counting uses upward rounding on
  a scale of \(10^{24}\).
* [audit_pairs101.py](audit_pairs101.py) recomputes the directions
  from modular powers, checks the full mass by integer arithmetic
  without intermediate rounding, and verifies the finite obstruction
  including trial division for \(P\). The exact reduced denominator
  of the mass has 6694 bits. The obstruction uses direct terms below
  50 million, authenticated flags at \(59\cdot101^3\) and \(101^4\),
  and the paired value at \(59^5\).

These computations use the stored recurrence data as premises. They
have no Lean verification claim.
