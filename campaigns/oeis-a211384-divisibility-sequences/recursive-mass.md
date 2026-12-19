# Jumps to powers of one prime with arbitrary cofactors

Write \(A\) for [A211384](problem.md). Define
\[
 L=L(X)=2+\log\log X,\quad H=H(X)=\log L(X),\quad
 h_0=H,\qquad h_{j+1}=\log\log\log h_j .
\]
All iterates here have fixed depth and \(X\) is sufficiently large.
For each prime \(r\), uniformly in \(r\), and each fixed \(d\ge0\),
\[
 \boxed{\displaystyle
 \sum_{\substack{2\le n\le X\\ A(n)=A(n-1)+1=r^t,\ t\ge1}}\frac1n
          \ll_d h_0h_1\cdots h_d\ \log h_d .}                 \tag{1}
\]
In particular one can use \(O_\epsilon(H(\log\log\log H)^{1+\epsilon})\)
for any fixed \(\epsilon>0\). The [previous moment bound](jump-mass.md)
was \(O(H\log H)\). For bounded numbers of distinct prime factors
of the index, the [ranked estimate](ranked-cofactors.md) is stronger.
The point of (1) is that neither the number of factors nor the
cofactor is restricted. The same bound holds for the gcd-one
condition in place of a unit step.

In a [relaxed example](recursive-example.md), even the sum over
mixed indices can exceed every constant times \(H\) along a
subsequence. The example works for every prescribed prime \(r\ge5\), with
nonminimal choices confined to a set of upper Banach density
zero. In that example one can attain each fixed finite product \(h_0\cdots h_d\) up to a constant. Thus a proof of
\(O(H)\) in the unrestricted case would require more information.
The argument here is informal and self-reviewed. It does not use
computed terms. The finite sieve inequality used below has a
[local Lean proof](lean-audit.md#missing_sets), including
[progressions](lean-audit.md#progression_missing_sets).

## A bound that can be iterated

Let \(S\) be any subset of the primes through \(X\) with
\(s\nmid q-1\) for \(s,q\in S\). For \(b\ge1\) coprime to all of \(S\),
sum \(1/n\) over **all** integers \(n\ge1\) supported on \(S\)
such that
\[
                   bn\not\equiv1\pmod s\qquad(s\in S).
\]
Let \(M(X)\) be the supremum over \(S,b\). Include \(S=\varnothing\)
and \(n=1\) where allowed. Thus \(M(X)\ge1\). For a term counted
in (1) take \(b=1\) and \(S=\{q\le X:q\text{ prime},\ r\mid A(q)\}\).
The prime steps ensure the condition on pairs in \(S\). The prime 2
has no smaller prime, so the initial exception causes no problem.
Index divisibility gives the support, and any \(s\in S\) dividing
\(n-1\) would violate the gcd condition.

We prove, with an absolute constant,
\[
                          M(X)\ll H\,M(H^{12}).                 \tag{2}
\]
Write \(D(y)=\sum_{s\in S,\ s\le y}1/s\) and
\(R(y)=\prod_{s\in S,\ s\le y}(1-1/s)^{-1}\). The
[two-residue bound](all-factors.md) gives
\[
 e^{D(y)}\asymp R(y)\ll 2+\log\log y,\qquad
 e^{D(y)}-e^{D(z)}\ll 1+\log(\log y/\log z)
                   \quad (y\ge z\ge3).                       \tag{3}
\]
For the difference sum the dyadic increments of \(e^D\), each
\(O(1/j)\) on \([2^j,2^{j+1}]\). Hence \(M(X)\ll L\) directly.
Combining this with (2) first gives \(M(X)\ll H\log H\).
Now \(H(H^{12})=\log\log\log H+o(1)\), and the same comparison
applies after each fixed number of iterations, proving (1).

## Isolating the small primes

Fix \(S,b\). Put \(W=H^{12},\ k=\lceil H\rceil\).
For \(n>1\) remove one copy of its largest prime \(q\).
Terms with \(D(q)\le\tfrac12\log H\) have total mass at most
\(O(\sqrt H\log H)\), since their remaining parts have mass
at most \(R(q)\ll\sqrt H\) and the weight of these \(q\)'s is
at most \(\tfrac12\log H\).

Use dyadic blocks \([Y,2Y)\) that contain at least one of the other
\(q\)'s, and put \(Z=Y^{1/(1024k)}\). Then
\[
 \log\log(2Y)\gg\sqrt H,\qquad
 Z>W,\qquad e^{D(2Y)-D(Z)}\ll1.                                \tag{4}
\]
Indeed \(e^{D(2Y)}>\sqrt H\), whereas (3) bounds the difference
of the exponentials by \(O(1+\log k)=o(\sqrt H)\). Also
\(P=\prod_{p\le W}p\) over all primes satisfies \(P<Y^{1/100}\)
for large \(X\), by \(\log P\le W\log W\).

For primes \(q\) in a block let \(F(q)\) be the total mass \(1/m\)
of \(m\) supported on \(S\) through \(2Y\) satisfying
\(bmq\not\equiv1\bmod s\) for all \(s\in S,\ s\le2Y\).
This enlarges the set of possible remaining parts.
At a fixed reduced class \(q\equiv a\bmod P\), impose only the
tests through \(W\). Writing \(m=uv\) with all primes of \(u\)
at most \(W\) and all primes of \(v\) larger, the weight of
\(u\)'s for fixed \(v\) is at most \(M(W)\). Apply its definition
to \(S\cap[2,W]\) and the multiplier \(bav\), which is coprime to
this set. Consequently the available mass before the other tests is
\[
                  \le M(W) R(2Y)/R(W).                        \tag{5}
\]
The part with \(v=1\) is at most \(M(W)\). Denote the remaining
mass after all tests by \(U(q)\).

## Collision estimate at the smaller cutoff

Suppose \(U(q)\ge1\). Sample \(k\) independent remaining parts with
probabilities \(1/(m U(q))\) on this set. With probability at least
\(1/2\) they are distinct, and
\[
 \sum_{s>W,\ s\ {\rm prime}}\frac1s
 \left(\sum_i{\bf1}_{s\mid m_i}
 +\sum_{i<j}{\bf1}_{s\nmid m_i m_j,\ s\mid m_i-m_j}\right)\le1. \tag{6}
\]
We give details since the earlier [collision bound](jump-mass.md#a-bound-for-collisions-of-two-residues)
alone requires a larger cutoff. Each atom has mass at most \(1/W\),
so coincidence has probability \(O(k^2/W)\). We can discard samples
with \(\omega(m)>H^2\), since the total weight of such parts is
\[
 \le 2^{-H^2}\prod_{s\in S}(1+2/(s-1))
          \le 2^{-H^2}R(X)^2 .
\]
Thus the single-index terms in (6) cost at most \(kH^2/W\).

Put \(V=L^{30}\). For distinct entries the expected pair loss from
\(s>V\) is \(o(1)\) by (4) of [jump-mass.md](jump-mass.md).
In fact it is bounded, over all pairs, by a constant times
\(k^2\sum_{s>V}(R(X)^2 L+R(X)(\log s)^2)/s^2\).
For that estimate only the unrestricted weights are needed, since
\(U(q)\ge1\). Equal draws are omitted in this expectation.

For \(W<s\le V\) we show that, except on a set of probability
\(o(1)\), each distinct pair with a member above \(\exp(H^7)\)
has fewer than \(k\) coincidence primes with \(s\nmid m_i m_j\).
This costs \(O(k^3/W)\).
If both entries are at most \(\exp(H^7)\), the number of distinct
prime divisors of their difference is at most \(H^7/\log 2\).
In that case use the cost \(O(k^2 H^7/W)\) for all such pairs
by summing the elementary bound on the number of prime divisors.

An entry above \(\exp(H^7)\) with no prime factor above
\(\exp(H^5)\) has negligible probability. Apply the weight
\(m^{1/(2H^5)}\) and extend to all integers supported on primes
through \(\exp(H^5)\). The Euler product is \(O(H^5)\) by the
same comparison as in the earlier collision proof, so the discarded
weight is \(O(H^5 e^{-H^2/2})\).

Otherwise write the large entry as \(u v\) with a prime
\(v>\exp(H^5)\), and denote the other entry by \(w\). For any
\(k\) distinct coincidence primes from \((W,V]\) counted in (6),
their product \(D_0\le V^k\) satisfies \(D_0^2<\exp(H^5)\).
Both \(u,w\) are units modulo \(D_0\), and \(v\) lies in the
single reduced class \(wu^{-1}\bmod D_0\). The weight \(1/v\)
of primes in that class above \(D_0^2\) through \(2X\) is
\(O(L/\varphi(D_0))\ll L/D_0\). Indeed the one-class sieve on the
progression parameter in each dyadic block of size \(z\ge D_0^2\)
costs \(O(z/(D_0\log z))\) primes, allowing the factor
\(\prod_{s\mid D_0}(1-1/s)^{-1}=O(1)\) for the omitted primes.
One may start the blocks at \(D_0^2\). This is the same sieve
as in the earlier proof with a squarefree modulus.

Sum over the \(k\)-subsets and over both remaining entries \(u,w\)
of unrestricted weight at most \(R(X)\) each. Even counting a
number several times for different \(v\)'s, the exception for a
specified ordered pair costs at most
\[
     O\left(R(X)^2 L\,\frac{(\sum_{W<s\le V,\ s\ {\rm prime}}1/s)^k}{k!}\right)
       \ \ll\ e^{3H}(C\log H/H)^k=o(k^{-2}).
\]
Here the sum of prime reciprocals is at most \(\log\log V+O(1)\).
Taking all pairs and using Markov's inequality for the primes
above \(V\) proves (6).

## Counting primes with the small residues fixed

For a tuple satisfying (6) fix its reduced class \(a\bmod P\) for
the prime variable as in (5). At each \(s\in S,\ W<s\le Z\)
let \(c_s\) count the distinct inverses of the invertible \(bm_i\)
modulo \(s\). Since \(b\) is a unit,
\[
             \sum_s c_s/s\ \ge\ k(D(Z)-D(W))-1 .
\]
For primes \(W<s\le Y^{1/1024}\) exclude 0 as well, setting
\(c_s=0\) for primes without an inverse test. The map from the
progression parameter \(j\) to \(a+Pj\) permutes residues at
each such prime. The [missing-set sieve](jump-mass.md#scope-and-checks)
with cutoff \(\lfloor Y^{1/5}\rfloor\) therefore gives at most
\[
 \ll \frac{Y}{\varphi(P)\log Y}
             \exp\{-k(D(Z)-D(W))\}                             \tag{7}
\]
possible \(q\)'s in this class.

In the [formal statement](lean-audit.md#progression_missing_sets)
take the common difference to be \(P\), translating the initial
value to the first progression member in the block. The bound on
the parameter counts positions in that progression. Use empty
forbidden sets at every prime dividing \(P\) and outside the
sieving range. The finite theorem is independent of the choices
of \(S,b\) in the present argument.

For completeness the numerator before division in the sieve is
\(O(Y/P+Y^{4/5})=O(Y/P)\), translating the interval for \(j\).
In the product \(\prod_s(1+(1+c_s)/s)\) over the sieving primes,
the weighted mean of the logarithm of a squarefree divisor is at
most \(8\log Y/1024+8k\log Z\le(\log Y)/64\). Thus at least half
the product survives truncation. Factoring off the single zero
class gives a factor \(\gg(\log Y)\varphi(P)/P\) by the prime
reciprocal estimate. The remaining product has logarithm at least
\(\sum c_s/s-O((k+k^2)/W)\). These facts give (7).

For each \(q\) with \(U(q)\ge1\), at least \(U(q)^k/2\) of the tuple
weight is good. Sum first over good tuples, using (5) to bound
their weight for each \(a\), then (7), \(1/q\le1/Y\) and the
\(\varphi(P)\) classes. By (3) and (4) the result is
\[
 \sum_{\substack{Y\le q<2Y,\ q\ {\rm prime}\\ U(q)\ge1}}
             U(q)^k/q\ \le\ (C M(W))^k/\log Y .
\]
The same estimate with an adjusted constant holds for \(F(q)^k\)
without the threshold, by the ordinary prime upper bound and
\(M(W)\ge1\). The sum of \(1/\log Y\) over the dyadic blocks is
\(O(L)\). Restricting to \(q\in S\) and applying Hölder gives
\(O(M(W)L^{1/k}D(X)^{1-1/k})\ll H M(W)\).
This proves (2), including \(n=1\) by adjustment of the constant.

The estimates are uniform in the multiplier only under the
coprimality assumption in the definition of \(M\). The small
multiplier \(bav\) need only be coprime to the smaller prime set.
The argument includes repeated prime factors and arbitrary exponents
in the Euler products. It places no upper bound on the full integer
in the definition of \(M\).
