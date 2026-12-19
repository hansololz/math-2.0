# Mixed jumps with a small exponent at any prime divisor

Let \(A\) be [A211384](problem.md) and \(X\ge 3\). In this note we count
all \(n\le X\) with at least two distinct prime factors for which
\[
                  A(n)=A(n-1)+1=r^t
\]
with \(r\) prime. The base can vary with \(n\). By index divisibility,
each prime \(p\mid n\) satisfies \(A(p)=r^{j_p}\) with \(j_p\ge 1\).
Set \(L=2+\log\log X,\ H=\log L,\ J=1+\log H\), using natural logarithms.

For any fixed \(\delta>0\), the reciprocal sum over these jumps with
**at least one** prime divisor satisfying the indicated condition obeys

| Condition at \(p\) | Upper bound for the sum of \(1/n\) |
| --- | --- |
| \(j_p\le p^{1-\delta}\) | \(O_\delta(HJ^2)\) |
| \(j_p\le p/(\log p)^{1+\delta}\) | \(O_\delta(H^2J)\) |
| \(j_p\le p/(\log p\,(\log\log p)^{1+\delta})\), \(p\ge 3\) | \(O_\delta((HJ)^{\delta/(1+\delta)} L^{1/(1+\delta)})\) |

Every row is \(o(L)\). The bounds hold with multiplicity, counting
a jump once for each qualifying distinct prime. They allow arbitrarily
many prime factors, including repeated powers, and apply even if
the qualifying prime is the largest. The [earlier bound](jump-mass.md)
on the full reciprocal sum is \(O(L)\). Thus any contribution of
that order would have to come from jumps with large exponents at
**every** prime factor. This is an informal proof with a self-review.
It does not exclude isolated counterexamples to [H3](power-transfer.md).
The finite estimate on a block with an arbitrary allowed exponent
set is [Lean-verified](lean-audit.md#exponent_block_mass). The
analytic estimates are outside that verification.

## Removing a prime factor

Partition just the prime indices with prime-power values into the sets
\(S_r=\{p\text{ prime}:A(p)=r^j,\ j\ge1\}\). These are disjoint.
If \(s,q\in S_r\), then \(s\nmid q-1\). For odd \(q\) this follows
from \(A(s)\mid A(q-1)=A(q)-1\) if \(s\mid q-1\), and for \(q=2\)
the claim is immediate. If a jump at \(n\) has base \(r\), then
\(s\nmid n-1\) for every \(s\in S_r\), for the same reason.

Choose arbitrary subsets \(E_r\subseteq S_r\cap[2,X]\), and write
\(e_r=\sum_{p\in E_r}1/p\). Let \(M(E)\) count the reciprocal sum
of the jumps, with multiplicity for \(p\mid n,\ p\in E_r\). We claim
\[
 M(E)\ll\min\left\{L\max_r e_r,\quad HJ\sum_r e_r\right\}.       \tag{1}
\]
Use zero for the maximum of an empty family. The constants are absolute.

Remove a single copy of the marked prime \(p\), leaving \(n/p>1\).
Take the largest prime \(q\) dividing what remains and put \(n=pqm\).
In particular we allow \(p=q\) and do not assume \(p<q\).
All prime factors of \(m\) belong to \(S_r\) and are at most \(q\).
For a dyadic block \(Y\le q<2Y,\ Y=2^a,\ a\ge1\), let
\(F_{S,b}(q)\) sum \(1/m\) over all positive integers supported on
primes in \(S\) through \(2Y\) for which
\[
                   bmq\not\equiv1\pmod s\quad(s\in S,\ s\le2Y).
\]
Here \(S=S_r\) and \(b\) can be any one prime. Use
\(G(S,b)=\sum_{q\in S,\,q\le X}F_{S,b}(q)/q\), with the indicated
block for each \(q\). For each nonempty \(E_r\) choose \(b_r\in E_r\)
maximizing \(G(S_r,b)\). Positivity gives
\[
      M(E)\le\sum_r\sum_{p\in E_r}\frac{G(S_r,p)}p
             \le\sum_r e_r G(S_r,b_r).                           \tag{2}
\]
The maximization is over a finite set and is done once for the entire
class, before summing the sieve bounds over primes or blocks.

## The sieve with a separate multiplier in each class

We give the details of the uniformity needed from the
[moment estimate](jump-mass.md#many-simultaneous-restrictions-on-the-largest-prime).
The two estimates are
\[
                 G(S,b)\ll HJ,\qquad
                 \sum_r G(S_r,b_r)\ll L.                          \tag{3}
\]
Use \(D(y)=\sum_{s\in S,s\le y}1/s\) and
\(R(y)=\prod_{s\in S,s\le y}(1-1/s)^{-1}\) for the current class.
The two-residue argument gives \(R(y)\asymp e^{D(y)}\ll2+\log\log y\)
for \(y\ge3\). In particular \(D(2X)\ll H\).
Take \(W=L^{30},\ K=\lceil 4H\rceil,\ Z_k=Y^{1/(512k)}\) and
\(\Delta_k=D(2Y)-D(Z_k)\).

For \(1\le k\le K\), the moment bound (5) of that proof gives
\[
 \sum_{Y\le q<2Y,\ q\ {\rm prime}}\frac{F_{S,b}(q)^k}q
       \le \frac{(C R(W)e^{\Delta_k})^k}{\log Y}.                \tag{4}
\]
Indeed the tuple sampling, repetition bound and collision estimate
there involve only the allowed \(m\)'s. At a sieving prime \(s>W\)
multiplication by \(b\) permutes the invertible residues unless
\(s=b\). Dropping that prime loses at most \(k/W\) from (7) there,
including when \(b\in S\). Thus the proof for a single class works
with the same absolute constants for arbitrary \(b\). No size bound
on \(b\) is needed.

At \(k=K\) the base \(R(W)e^{\Delta_K}\ll J\) when \(Z_K\ge W\).
Indeed the dyadic difference bound in [all-factors.md](all-factors.md)
gives \(e^{D(2Y)}-e^{D(Z_K)}\ll1+\log K\), and
\(R(W)\ll 2+\log\log W\ll J\). If \(Z_K<W\), use
\(F_{S,b}(q)\le R(2Y)\ll J\) directly since
\(\log Y<512K\log W\). Summing the moments over the blocks costs
\(O(L)\) since \(\sum_{2^a\le X}1/\log(2^a)\ll L\), with \(a\ge1\).
Hölder on the primes of \(S\) now gives the first estimate in (3)
because \(L^{1/K}\) is bounded.

There are \(O(J)\) classes with \(D(W)>1\), by disjointness and
the prime reciprocal sum through \(W\). Their combined cost is
\(O(HJ^2)=o(L)\). For the other classes work in one block.
The terms with all prime factors of \(m\) at most \(W\), including
\(m=1\), cost \(O(1)\) per \(q\) since \(R(W)\ll1\).
Let \(U(q)\) denote the remaining mass. For \(U(q)\ge1\) the same
sampling proof as in (4) gives
\[
 \sum_{\substack{Y\le q<2Y,\ q\ {\rm prime}\\ U(q)\ge1}}
   \frac{U(q)^k}{q}\le
   \frac{(C' e^{\Delta_k}\min(1,D(2Y)))^k}{\log Y}.              \tag{5}
\]
For this estimate every sampled number has a prime divisor from
\(S\) through \(2Y\). Before sieving, its total available weight is at
most \(R(2Y)\min(1,D(2Y))\) by summing over multiples of each prime.
The bound on collisions for a restricted set of mass at least one
is unchanged.

Choose the largest \(k\le K\) with \(\Delta_k\le c\), for an
absolute \(c\ge1\) large enough that 1 always qualifies. This is
possible by the reciprocal sum over all primes. For each \(k<K\),
only \(O(1+\log(k+1))\) classes can have this choice because each
has \(\Delta_{k+1}>c\) and their disjoint prime masses on
\((Z_{k+1},2Y]\) sum to \(O(1+\log(k+1))\). These estimates also
hold for \(Z_{k+1}<2\) by the resulting bound on \(\log Y\).
Fix \(M\ge\max(1,2C'e^c)\). The portion with \(U(q)\le M\) and
the small supported terms together cost \(O(1/\log Y)\) over all
classes, since each \(q\) belongs to at most one. For \(U(q)>M\)
use \(U(q)\le U(q)^k/M^{k-1}\) and (5). Summed over classes this
costs at most
\[
 \frac{M}{\log Y}\left(\sum_{1\le k<K} O(1+\log(k+1))2^{-k}
                + 2^{-K}\sum_r D_{S_r}(2Y)\right)
     \ll 1/\log Y .
\]
Here \(D_{S_r}\) denotes the sum for the indicated class and their
total is \(O(L)\). Each use of the moment estimate can sum over
all primes of the block even though the contribution to \(G\)
is restricted to the class. Summing the blocks proves (3).
Together (2) and (3) prove (1).

## Counting exponents and choosing the cutoff

Split the marked primes at \(P\ge 3\). Those through \(P\) cost
\(O(HJ(1+\log\log P))\) by the second bound in (1). For a fixed
base \(r\), distinct indices have distinct exponents by strict
increase. Hence in \([2^a,2^{a+1})\) a cap \(j_p\le T_a\)
gives at most \(\lfloor T_a\rfloor\) choices and mass at most
\(2^{-a}T_a\). For the three conditions in order, summing from
\(a=\lfloor\log_2 P\rfloor\) to infinity bounds the remaining
mass per class respectively by
\[
 O_\delta(P^{-\delta}),\qquad
 O_\delta((\log P)^{-\delta}),\qquad
 O_\delta((\log\log P)^{-\delta})
\]
for large \(P\). Indeed the dyadic bounds are respectively
\(O_\delta(2^{-a\delta})\), \(O_\delta(a^{-1-\delta})\) and
\(O_\delta(1/(a(\log a)^{1+\delta}))\). The first bound in (1)
multiplies each tail by \(O(L)\). Choose respectively
\[
 P=L^{1/\delta},\qquad \log P=L^{1/\delta},\qquad
 \log\log P=(L/(HJ))^{1/(1+\delta)} .
\]
These choices prove the table. More generally any nonnegative caps
with \(\sum_a 2^{-a}T_a<\infty\) give \(o(L)\) by first holding
\(P\) fixed and then sending it to infinity.

The [least-multiple growth bound](upper-growth.md) supplies a further
application. If \(\log r\ge p^{\sigma-1+\delta}\) at even one prime
factor, then \(j_p\le28p^{1-\delta}\). A constant factor in the cap
does not affect the first estimate. The same conclusion holds with
\(0.225+\delta\) in the exponent since \(\sigma<1.225\).
The exponent-counting results alone use strict increase, divisibility
and prime steps. This last application also uses minimality.

## Extension to all divisors, including the index

For a mixed jump to \(r^t\), put \(A(d)=r^{j_d}\) for **every**
divisor \(d>1\) of \(n\). Fix nonnegative real numbers \(T_a\) with
\(\sum_{a\ge1} 2^{-a}T_a<\infty\). Then
\[
 \sum_{\substack{n\le X\ {\rm as\ above}}}\frac1n
       \#\{d\mid n:d>1,\ j_d\le T_{\lfloor\log_2 d\rfloor}\}
                  =o(L).                                        \tag{6}
\]
In particular all three conditions in the table give \(o(L)\)
when tested at any divisor in their domains. At \(d=n\) the
exponent being tested is \(t\) itself. We do not claim all the
same quantitative rates for this extension.

First consider proper divisors with \(\omega(d)\le L\), where
\(\omega\) counts distinct prime factors. Replace the marked prime
in (2) by \(d\), so \(E_r\) now consists of such integers \(d>1\)
with \(A(d)=r^{j_d}\) satisfying the cap. The largest prime of
\(n/d\) still exists. The only change in (4) and (5) is the loss
at primes \(s>W\) dividing \(b=d\). Their total loss is at most
\(k L/W=o(1)\). Thus (1) still holds. Through any fixed \(P\) the
sum of \(e_r\) is at most \(\sum_{2\le d\le P}1/d\), since the base
is unique. This portion costs \(O_P(HJ)=o(L)\). Above \(P\) each
\(e_r\) is at most \(\eta(P)=\sum_{a\ge\lfloor\log_2 P\rfloor}
2^{-a}T_a\), again by strict increase. This portion costs
\(O(L\eta(P))\).

For the discarded divisors write \(D_r=D_{S_r}(X)\),
\(R_r=R_{S_r}(X)\). All prime divisors of \(n\) belong to \(S_r\).
Allow all pairs \(d,m\) supported there through \(X\), with
\(n=dm\), \(m>1\). The contribution with \(\omega(d)>L\) is at most
\[
 2^{-L}\sum_r (R_r-1)
             \prod_{p\in S_r,\ p\le X}(1+2/(p-1))
 \le 2^{-L}\sum_r (R_r-1) R_r^2=o(1).
\]
Indeed the product counts \(d\) with weights \(2^{\omega(d)}/d\),
each factor is at most \((1+1/(p-1))^2\), and
\(R_r-1\ll D_r e^{D_r}\ll L D_r\) with \(\sum_r D_r\ll L\).

Finally take \(d=n\). The part through fixed \(P\) costs \(O_P(1)\).
The remaining mass in each class is at most \(\eta(P)\).
For \(0<u\le1\) at most \(O(L/u)\) classes have \(D_r>u\).
In the other classes the mixed condition gives a second bound.
Every such index is divisible by some pair of different primes
\(p,q\in S_r\). Summing the weights of all supported multiples of
\(pq\) bounds its class contribution by \(R_r D_r^2/2\ll uD_r\).
The full-index tail is therefore \(O(L(u+\eta(P)/u))\).
First let \(X\) tend to infinity with \(P,u\) fixed, then \(P\)
tend to infinity, then \(u\) tend to zero. This proves (6).

### Checks on the deduction

The proof needs disjoint classes only for prime indices whose entire
term is a prime power. Overlapping classes of prime divisors of the
term would invalidate both the last sum and the varying-class
argument. The removal of a proper divisor can leave a single prime,
so \(m=1\) must be included in (4). It cannot handle \(d=n\), which
is why that case uses the two distinct prime divisors directly.
The estimates are uniform in the allowed sets of exponents. The
same proof works when at most \(\lfloor T_a\rfloor\) positive
exponents are permitted in each block for each base, even if they
are not consecutive.
