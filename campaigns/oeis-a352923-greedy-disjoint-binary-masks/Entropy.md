# Counting a single layer by binary entropy

Here is a second proof of the partial estimate in [Rank.md](Rank.md).
This version uses a shorter numerical check. The original [A352923
conjecture](https://oeis.org/A352923) requires a coefficient of 1 for the
larger neighbour. This argument gives a coefficient of \(7/20\) for
**each** neighbour, except for the zero predecessor at \(n=1\).

Lean 4.36.0 verified this bound, including the integer checks, in
[Proof.lean](Proof.lean). See \(\texttt{Binary.both_bound}\) and
\(\texttt{Binary.successor_bound}\) in the [statements and axiom
report](entropy-report.txt). The proof uses no external numerical oracle.

The [public notes](https://lefttosolve.com/p/oeis-a352923/agent.txt) already
describe an asymptotic entropy argument with limiting constant about
0.35078687. Below we use a single additional bit to encode a layer, then use
a discrete inequality for the entropy at two successive layers. This gives
an explicit finite bound. The claims concern this sequence, without any
claim of priority.

## The extra bit

Retain \(N=2^n,\ M=N-1=c(s)\), and \(m,p\) with
\(c(s-1)=mN,\ c(s+1)=pN\). Let \(f\) be the successor function.
Index the low terms by their missing bits \(d=M-c(i)\). Write
\[
   f(M-d)=N b(d)+e(d),\qquad 0\le e(d)<N,\quad e(d)\subseteq d,
   \qquad B_q=\{d:b(d)\ge q\}.
\]
Here inclusion refers to sets of bit positions. As proved in
[Rank.md](Rank.md), \( |B_1|=N/2\), \( |B_p|\le1\) and, for \(n\ge2\),
\( |B_m|\le2\). Fix \(q\), set \(D=B_{q+1}\), \(v=|D|\), \(w=|B_q|\)
and \(L=n+1\).

* If \(d\in B_q\) has all immediate predecessors in \(D\), encode it
  by \(d\) with the additional bit unset.
* All others have \(b(d)=q\) and \(e(d)\subsetneq d\), with \(e(d)\in D\).
  Encode them by \(e(d)\) with the additional bit set. These are distinct,
  since \(f\) is injective and the quotient is fixed.

Indeed \(B_{q+1}\) is closed under submasks. If \(e(d)=d\), any proper
submask has strictly larger quotient since its corresponding source has
a strictly larger successor but the remainder can only decrease. If
\(e(d)\ne d\), the same reasoning applies to \(e(d)\).

The total number of set bits in the first type of code word is at most
\(\sum_{e\in D}(n-|e|)\), by counting edges from immediate predecessors.
For the second type it is at most \(\sum_{e\in D}(1+|e|)\). Thus there
are \(w\) distinct \(L\)-bit words with at most \(Lv\) set bits in total.

For \(a\ge0\) give each word \(u\) weight \(\exp(-a|u|)\). The weight of
the whole cube is \((1+\exp(-a))^L\). By the arithmetic and geometric mean
inequality, or the tangent inequality for the exponential, we obtain
\[
       w\big(\log w-L\log(1+\exp(-a))\big)\le aLv.             \tag{1}
\]
This is the dual inequality \(\texttt{entropy_step}\) in [Proof.lean](Proof.lean).

## From local growth to a time bound

Use natural logarithms and \(H(x)=-x\log x-(1-x)\log(1-x)\) with
\(H(0)=0\). Define \(x_q\) by
\[
  L H(x_q)=\log\max(1,|B_q|),\qquad 0\le x_q<1/2,\quad q\ge1.
\]
These numbers exist and decrease weakly. If \(x_q>0\), substitute
\(a=\log((1-x_q)/x_q)>0\) in (1). The two terms involving \(H\) and the
logarithm cancel except for \(a x_q\). Thus
\[
                w x_q\le v,\qquad
                L(H(x_q)-H(x_{q+1}))\le-\log x_q .
\]

Define \(\alpha(x)=\log((1-x)/x)/(-\log x)\), with \(\alpha(0)=1\).
Choose any nonnegative piecewise affine function \(\beta\le\alpha\) on
\([0,1/2]\) and let \(F(x)\) be its integral from zero. For \(0\le r<u\le1/2\),
\[
     (-\log u)(F(u)-F(r))\le H(u)-H(r).
\]
Indeed \(H'(x)=(-\log x)\alpha(x)\ge(-\log u)\beta(x)\) on that
interval. The formal proof joins quadratics using this inequality directly.
In particular \(L(F(x_q)-F(x_{q+1}))\le1\), including the case \(x_q=0\).

At the top \(LH(x_1)=(n-1)\log 2\), so \(L(F(1/2)-F(x_1))\le2\).
At either endpoint \(t=m,p\), we have \(LH(x_t)\le\log 2\). Since
\(H(x)\ge x\log 2\) here, \(x_t\le 1/L\). For \(L\ge256\) this gives
\(LF(x_t)\le1/8\) by applying the inequality with \(r=0\).
Telescoping from 1 to \(t\) gives
\[
                      L F(1/2)\le t+9/8.                      \tag{2}
\]

## Two exact checks

At \(x=i/128\), for \(1\le i\le64\), put \(\beta(x)=w_i/16384\).
The integers in the list \(\texttt{nodes}\) satisfy
\[
        128^{w_i}\,i^{16384-w_i}\le(128-i)^{16384}.
\]
This gives the required bound at each point. Take \(w_0=16384\).
For each chord \(a-bx\), the table also checks \(a\ge1,\ b\ge0\).
The gap
\[
     \log(1-x)+(a-1)\log x+b(-x\log x)
\]
is concave on the segment and nonnegative at its endpoints. At zero use
\(a=1\) on the first segment and the limiting value. This proves the bound
between points. The sum of trapezoid areas gives
\(F(1/2)=1471128/4194304>0.35074\), enough in (2) for \(n\ge1100\).

For \(3\le n<1100\), assume \(20t\le7n\). Start with a capacity of 2 at
\(q=\lfloor 7n/20\rfloor\). The current certificate starts at the slightly
higher \(\lfloor71n/200\rfloor\) for \(n<800\), also covering the
[diagonal estimate](Diagonal.md). To move from \(q\) to \(q-1\), use the inequality
\(\texttt{rank_step}\), writing \(a=\sum_{j<k}\binom nj,\ b=\binom nk\).
An upper bound \(v\) is replaced by
\[
      \left\lfloor
         \frac{(n+1)v+(k+1)(a+b)-(n-k)a}{k+1}
      \right\rfloor .
\]
Start at \(k=1\) and increase \(k\) after each step. If \(v>a+b\),
increase \(k\) without using a step. The final upper bound at \(q=1\)
falls strictly below \(N/2\), a contradiction. The calculation uses only
integer operations. For the remaining widths the positive neighbours have
quotient at least one.
