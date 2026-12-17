# Where a small ratio can occur at a prime power

Fix a prime \(r\), an integer \(h\ge1\), and real numbers
\(\lambda>2^h,\ 0<\alpha<h\). Consider the odd primes \(q\) such that
\[
       A(q)=r^j\quad(j\ge1),\qquad
       A(\lfloor\lambda q\rfloor)\le q^\alpha A(q).              \tag{1}
\]
There is a restriction on the **scales** containing such primes.
Put \(I_i=[\exp(\exp i),\exp(\exp(i+1)))\) for integers \(i\ge1\).
Among the first \(J\) intervals, the number containing even one
prime satisfying (1) is
\[
                            O(J/\log J).                       \tag{2}
\]
The constants may depend on the fixed parameters. In particular,
take \(r=7,\lambda=5,h=2\). For any fixed \(0<\epsilon<2\),
a possible H3 example with
\[
     A(q)=7^j,\qquad A(5q)=7^t,\qquad
     t-j\le (2-\epsilon)\log_7 q
\]
must lie in these sparse intervals. Neither (1) nor its proof
requires a jump at the larger index. The restrictions concern the
location of small ratios. They allow isolated examples of any size.

## A pair of earlier prime powers

Choose \(\alpha/h<\gamma<1\). Take \(2<\mu<\lambda^{1/h}\) with
\(\mu\le3\). There exists a fixed \(\delta>0\) such that, for
every sufficiently large \(x\), if two odd primes \(d<e\) satisfy
\[
      e\le x^\delta,\qquad A(d)\ge x^\gamma,\qquad A(d)\mid A(e),
\]
then
\[
              A(\lfloor\lambda x\rfloor)>x^\alpha A(x)          \tag{3}
\]
for integer \(x\).

Indeed let \(x_0=x,\ y_j=\lfloor\mu x_j/2\rfloor,\ x_{j+1}=2y_j\)
for \(0\le j<h\). In particular \(x\le x_j\le\lambda x\) and
\(x_h\le\lfloor\lambda x\rfloor\). At every stage the progression
\[
              t\equiv1\bmod d,\qquad 2t\equiv1\bmod e
\]
is reduced modulo \(D=de\le x^{2\delta}\).
The [uniform prime estimate](multipliers.md#an-obstruction-from-two-earlier-primes)
gives at least a constant times
\[
       \frac{x_j}{D^{3/2}\log x_j}
          \gg_{\lambda,\mu} \frac{x^{1-3\delta}}{\log x}
\]
primes in \((x_j,y_j]\) in this class. In that argument replace
\(3x/2\) by \(\mu x_j/2\), take \(1/C=\delta\), and choose
\(1-3\delta>\gamma\) as well as the requirements there. The
interval still has fixed positive relative length, so the
short-interval hypothesis holds for all sufficiently large \(x\).
This is the analytic input from Thorner and Zaman,
[Theorem 1.1 and (1.7)–(1.8)](https://arxiv.org/pdf/2108.10878).
The count exceeds \(x^\gamma\), and the other input to the
[common-factor inequality](common-bound.md#unbounded-common-factors)
is \(A(d)+1>x^\gamma\). Thus
\(A(x_{j+1})>x^\gamma A(x_j)\). Iterate \(h\) times and use
\(h\gamma>\alpha\).

## Counting occupied intervals

Call \(i\) occupied if (1) holds somewhere in \(I_i\).
Let \(c>0\) be as in the [growth estimate](progressions.md)
\(\log A(d)\ge c\log d\log\log d\) for large \(d\).
Choose constants \(H,K>1\) with
\(\exp(1-H)<\delta\) and \(c\exp(K)/2>\gamma\exp(1)\).
For any sufficiently large occupied \(j\), at most one earlier
occupied index can lie in
\[
                       [j-\log j+K,\ j-H].                     \tag{4}
\]
Otherwise take \(x=q\) in \(I_j\) satisfying (1) and primes
\(d<e\) from two distinct earlier occupied intervals in (4).
Then \(\log e\le\exp(j-H+1)<\delta\log q\), and
\[
 \log A(d)\ \ge\ c\,\frac{\exp(j+K)}{j}\,(j-\log j+K)
            > \gamma\exp(j+1)>\gamma\log q.
\]
Both earlier values are powers of the same prime \(r\), hence
\(A(d)\mid A(e)\) by strict increase. Equation (3) contradicts (1).

Partition the integer indices between \(\sqrt J\) and \(J\) into
consecutive blocks of length \(\lfloor(\log J)/3\rfloor\),
allowing a shorter last block. For large \(J\), at the last
occupied index \(j\) of any such block the entire earlier part
of the block lies above \(j-\log j+K\). At most one earlier
occupied index is at distance at least \(H\) by (4), with at most
\(\lceil H\rceil\) closer indices. The number of occupied indices
in a block is therefore uniformly bounded. Adding the initial
\(\sqrt J\) proves (2).

## Scope

This is an informal argument with a self-review. The finite
inequality **Lowell.coprime_pair_growth** is [checked in Lean](lean-audit.md).
The uniform distribution estimate for primes, the growth rate used
in (4) and the counting of intervals are separate. The constant
\(\mu>2\) is needed for a positive relative interval length.
At \(\alpha=h\) the choice of \(\gamma\) fails. The argument fixes
the base \(r\) before counting. A union over arbitrarily many different
bases would need an additional estimate.
