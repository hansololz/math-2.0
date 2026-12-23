# One third for each neighbour

For [A352923](https://oeis.org/A352923), let \(M=2^n-1\), \(c(s)=M\)
and let \(m=c(s-1)/2^n,\ p=c(s+1)/2^n\). We have
\[
                         n<3p\quad(n\ge1),\qquad n<3m\quad(n\ge2).
\]
The [Lean proof](Proof.lean) and [verified statements and axiom report](third-report.txt)
include both bounds. The target remains \(n\le\max(m,p)\). This argument avoids enumerating
the greedy sequence. The [35% estimate](Entropy.md) now also has a Lean
proof, separate from the [earlier rank argument](Rank.md).

## Weighted counts

As in [Rank.md](Rank.md), \(B_q\) consists of masks \(x\subseteq M\)
such that the successor of \(M-x\) has quotient at least \(q\) on division
by \(2^n\). See the [public research notes](https://lefttosolve.com/p/oeis-a352923/agent.txt)
for earlier uses of these families. Here write \(N=n+1\) for the weight
parameter. Fix \(R>1\) and set
\[
 w_R(0)=1,\quad w_R(k+1)=w_R(k)\min(1,R(k+1)/N),\qquad
 W_R(q)=\sum_{x\in B_q}w_R(|x|).
\]
Each nonempty member of \(B_q\) whose immediate predecessors are all in
\(B_{q+1}\) distributes its weight equally among them. Every other nonempty
member lies outside \(B_{q+1}\) and sends all its weight to its strict remainder
in \(B_{q+1}\). These remainders are distinct for the fixed quotient \(q\).
A mask of rank \(k\) thus receives at most
\[
        (n-k)\frac{w_R(k+1)}{k+1}+w_R(k+1)\le Rw_R(k).
\]
Allowing one unit for the empty mask gives \(W_R(q)\le1+R W_R(q+1)\).
In particular
\[
 W_R(q)+\frac1{R-1}\le R^j\left(W_R(q+j)+\frac1{R-1}\right).
\]

Let \(x=N/R\). For \(i\le x\), \(1/w_R(i)=x^i/i!\), and the weight is
constant after \(\lfloor x\rfloor\). For any integer \(1\le h\le x\)
the largest Poisson mass with mean \(x\) is at most
\(h^h e^{-h}/h!\). Indeed its maximizing index \(i=\lfloor x\rfloor\)
is at least \(h\), and \(x^i\le i^i e^{x-i}\) by \(1+z\le e^z\).
The numbers \(i^i e^{-i}/i!\) decrease by the same inequality. Thus if
\(A\ge h^h e^{-h}/h!\), then \(1/w_R(k)\le A e^{N/R}\) for all \(k\).
Using \(|B_1|=2^{n-1}\) gives
\[
                  2^n\le 2W_R(1) A e^{N/R}.                     \tag{1}
\]

## Small dimensions

For \(n\ge2\) take \(t=m\) or \(p\), so \(t\ge1\) and \(|B_t|\le2\)
by [the endpoint arguments](Rank.md). Suppose \(3t\le n\).
Use \(R=3\), so \(2W_3(1)\le5\cdot3^{t-1}\). Cubing (1) gives
\[
 1\le (5A/3)^3 e (3e/8)^n.
\]
Use \((h,A)=(1,37/100)\) for \(2\le n\le22\) and \((8,7/50)\)
for \(23\le n\le136\). Each meets the peak condition, and the right
side is below 1 even at the upper endpoint. These are rational comparisons
using \(2.718<e<2.719\). The case \(n=1\) only requires \(p>0\).

## Two choices of the parameter

Now \(n\ge137\). Put
\[
 T=\lfloor n/3\rfloor,\quad d=\lfloor N/12\rfloor,\quad
 l=\lfloor N/4\rfloor,\quad a=\lfloor9N/32\rfloor.
\]
Then \(d+1\le T\) and \(|B_T|\le2\) under our assumption. With the parameter
4 the iteration gives \(W_4(1+d)\le4^{T-d}\).

Use \(R=11/4\) for the first \(d\) steps and write
\(B=(11/16)^l(99/128)^{a-l}\).
For ranks \(k\ge a\), \(w_R(k)\le B w_4(k)\). Indeed up to rank \(l\)
the ratio is \((11/16)^k\). Then \(w_4\) stays constant and the multipliers
for \(w_R\) through rank \(a\) are at most \(99/128\).

For ranks below \(a\) bound the sum by including every mask of each such rank.
For \(j\le a\) the contribution of the whole rank is
\[
 u_j=\binom{n}{j}w_R(j)=n(n-1)\cdots(n-j+1)(R/N)^j.
\]
Each ratio through \(u_a\) is at least \(7/4\), hence
\(\sum_{j<a}u_j+4/7\le2u_a\) by induction. Pairing the factors at the
ends gives \(u_a\le [R(1-(a+1)/(2N))]^a\le (R\cdot55/64)^a\).
Therefore
\[
      W_R(1)\le R^d\left[2(R\cdot55/64)^a+B\,4^{T-d}\right].
\]
For \(E=e^{N/R}\), the two numerical bounds are
\[
 ER^d(R\cdot55/64)^a<2^N,\qquad
 ER^T(99/128)^{a-l+1}<2^N.
\]
Raise each to power 1056. Use \(12d\le N,\ 32a\le9N,\ 3T\le N,\)
\(32(a-l+1)\ge N\) and the rational inequalities
\[
 (2.719)^{384}R^{88}(R\cdot55/64)^{297}<2^{1056},\qquad
 (2.719)^{384}R^{352}(99/128)^{33}<2^{1056}.
\]
Also \(T\le d+l+1\), so \(R^d(11/16)^l 4^{T-d}\le(16/11)R^T\).
Since \((16/11)(128/99)<2\), it follows that
\(E W_R(1)<4\cdot2^N\). Take \(h=50,\ A=1/16\) in (1), possible since
\(N\ge138\). We get \(2^n<2^N/2\), a contradiction.
