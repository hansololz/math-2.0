# A growing cutoff for powers

At the index \(n=b^k\), the small divisors of \(n-1\) can give
no more information than the divisors of \(b-1\), even when the
cutoff grows with \(k\).

Write \(\log_i\) for the \(i\)-fold iterated natural logarithm. There is
an absolute \(c>0\) and an unbounded sequence of primes \(s\) such that
for **every** integer \(b\ge2\), **every** \(t\ge0\), and \(k=s^t\),
\[
 d\mid b^k-1,\qquad 1\le d\le
 c s\log s\,\frac{\log_2 s\,\log_4 s}{\log_3 s}
 \quad\Longrightarrow\quad d\mid b-1.                         \tag{1}
\]
In particular, take \(b=2\) and \(k=s^2\). The predecessor is composite
since \(2^s-1\) is a proper factor greater than 1. The only predecessor
divisor in (1) is 1. Thus **even allowing every divisor of the index**
there is no crossed pair with a common factor of the two terms in this
range, because \(A(1)=1\). The cutoff here is of order
\[
 \sqrt{k}\log k\,\frac{\log_2 k\,\log_4 k}{\log_3 k}.
\]
For \(b\ge3\), one can take \(k=s\) and still have a composite
predecessor, since \(1<b-1<b^s-1\). A common term factor with any
available predecessor divisor then implies one with \(A(b-1)\).
See [the fixed-cutoff equivalence](smooth.md#what-a-fixed-predecessor-cutoff-can-prove).
This result explains a limit of that approach. It leaves the unit
jump question open.

## Finite implications

Let \(s\) be prime, \(0\le M<s\), and suppose none of the integers
\(1+js\) for \(1\le j\le M\) is prime. For every positive \(d\le sM\),
we have \(s\nmid\varphi(d)\). Indeed, in the factorization
\[
 \varphi(d)=\frac{d}{\prod_{\ell\mid d}\ell}
              \prod_{\ell\mid d}(\ell-1)
\]
over distinct primes, divisibility of the first factor by \(s\) would
give \(s^2\mid d\). Divisibility of any \(\ell-1\) by \(s\) would put
\(\ell\) among the excluded primes. Now if \(d\mid b^{s^t}-1\),
then \(b\) is a unit modulo \(d\) and its order divides both \(s^t\)
and \(\varphi(d)\). Hence \(d\mid b-1\).

To exclude the primes \(1+js\), take a modulus \(P\) and \(u\) with
\(us\equiv1\bmod P\). Suppose that for each \(1\le j\le M\) some
integer \(1<l\le s\) divides both \(P\) and \(u+j\). Then
\(l\mid (u+j)s\) implies \(l\mid1+js\), and \(l<1+js\).

For any fixed \(M\), take \(P=(M+1)!\), \(u=1\), and arbitrarily
large primes \(s\equiv1\bmod P\) by Dirichlet's theorem. We may use
\(l=1+j\) throughout. This proves the implication for a cutoff \(Ms\)
with any fixed multiplier. These three steps are **covered_predecessor**,
**covered_progression** and **proportional_cutoff** in
[Proof.lean](Proof.lean).

## Allowing the multiplier to grow

The following analytic argument is an informal proof. Let \(P\)
be the product of primes up to \(x\). Let \(Y(x)\) be the longest
run of consecutive integers each sharing a factor greater than one
with \(P\). Ford, Green, Konyagin, Maynard and Tao,
[Long gaps between primes](https://arxiv.org/pdf/1412.5029)
(v3, equations (1.2) and (1.3)), prove
\[
 Y(x)\gg x\log x\,\frac{\log_3 x}{\log_2 x}.
\]
We use the covered-interval estimate itself. A statement merely giving
a large prime gap would not ensure such small factors.

Take \(u\) immediately before a longest run, translating by multiples
of \(P\) to make \(u>0\). Maximality implies \(\gcd(u,P)=1\).
By [Linnik's theorem](https://www.impan.pl/shop/publication/transaction/download/product/83078)
(as stated in Xylouris, 2011, p. 65), there is a prime
\(s\equiv u^{-1}\bmod P\) with \(s\le C P^L\) for absolute \(C,L\).
Necessarily \(s>x\), since every prime up to \(x\) divides \(P\).
By the Chebyshev bound \(\log P=O(x)\), so \(x\gg\log s\).
The lower bound for \(Y(x)\) thus gives
\[
 Y(x)\gg \log s\,\frac{\log_2 s\,\log_4 s}{\log_3 s}.
\]
Here \(x\log x\,\log_3 x/\log_2 x\) is eventually increasing and a
fixed positive factor on \(x\) changes the estimate by a bounded factor.
Choose \(M\) as the floor of a sufficiently small positive multiple
of the last expression. Then \(M\le Y(x)\) and \(M<s\) for large \(x\).
Each \(u+j\) for \(1\le j\le M\) shares a prime \(l\le x<s\) with \(P\).
The finite implications give (1), decreasing the constant to absorb
the floor. As \(x\) increases the primes so obtained are unbounded.
