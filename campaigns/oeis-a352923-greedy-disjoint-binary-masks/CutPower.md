# A lower bound at every low visit

Fix \(N=2^n,\ M=N-1=c(s)\), with \(n\ge3\). A low term is below \(N\).
Just before time \(t\le s\) define
\[
 e_t(d)=\min\{q\ge0:qN+d\notin\{c(0),\ldots,c(t-1)\}\}.
\]
For each low \(x\) still to be visited, let \(d=M-x\) and give it
weight \(2^{e_t(d)}\). Let \(P_t\) be the sum of those weights. Then
\[
                  c(t)<N\quad\Longrightarrow\quad
                  P_t \ge 2^{\lfloor 7n/20\rfloor+1}.
\]
Lean 4.36.0 verified [Binary.Cut.potential_bound](Proof.lean).
See the [printed statement and axioms](power-report.txt).

At \(t=s\), only \(M\) remains. Its next term is \(pN\), with \(p=e_s(0)\).
Thus the theorem recovers the strict 35% successor bound. The numerical
[experiments](Experiments.md) suggest \(P_t\ge N\), which would give
\(p\ge n\). The potential can decrease. The proof below compares all cuts
to the same bound and needs no monotonicity in \(t\).

## Counting partially filled layers

Hold \(t\) fixed. The low words before \(t\) are called processed. For each
low word \(x\), set \(d=M-x\) and \(b(x)=\lfloor f(x)/N\rfloor\), where
\(f\) is the successor. Define its contribution in layer \(q\ge0\) by
\[
 u_q(x)=
 \begin{cases}
  2^q[\,b(x)\ge q\,] &\text{if processed},\\
  2^{\min(e_t(d),q)} &\text{otherwise}.
 \end{cases}
 \qquad
 v_q=\left\lceil 2^{-q}\sum_{x<N} u_q(x)\right\rceil .
\]
Then \(v_0=N\), and \(v_q\) is nonincreasing in \(q\). For one transition
define two families of subsets of the \(n\) bit positions.

* \(C\) consists of the remainders \(f(x)\bmod N\) of processed \(x\)
  with \(b(x)=q\). They are distinct.
* \(D\) consists of the missing masks \(M-x\) with \(u_{q+1}(x)=2^{q+1}\).

For each \(x\), the difference \(u_q(x)-u_{q+1}(x)\) equals \(2^q\)
on processed words of quotient \(q\), equals \(-2^q\) on words
corresponding to \(D\), and vanishes elsewhere. Summing and rounding gives
\[
             v_q+|D|\le |C|+2v_{q+1},\qquad |D|\le v_{q+1}.
\]
At \(q=0\) we have \(|C|\le|D|\). For any processed \(x\) with low
successor, \(M-x\) comes after \(x\). If it has already been processed,
its successor is high, since all submasks of \(x\) are used. If it is
still pending, \(e_t(x)\ge1\) because \(x\) was used. Either way
\(x\) belongs to \(D\). Thus \(v_1\ge N/2\).

Every immediate deletion \(z\) from \(y\in C\) lies in \(D\).
Indeed write \(f(x)=qN+y\). Then \(M-z\) strictly contains \(x\).
If already processed, its successor is larger than \(f(x)\) but has
remainder at most \(z<y\), forcing a larger quotient. Otherwise all
\(jN+z\), \(0\le j\le q\), were smaller available options at \(x\)
unless previously used. Thus all were already used and \(e_t(z)>q\).

## Extending the rank and entropy inequalities

Set \(w_q=\min(v_q,N/2)\). At each step we have two families as above
and a nonnegative integer \(a\) with
\[
              w_q\le |C|+|D|+2a,\qquad w_{q+1}=|D|+a.
\]
Take \(a=v_{q+1}-|D|\) when \(v_{q+1}\le N/2\). Otherwise take both
families empty and \(a=N/2\).

In the finite part of [the rank argument](Entropy.md), the coefficient
of \(w_q\) is \(j+1\), and that of \(w_{q+1}\) is \(n+1\).
Thus the same inequality holds when \(2j+1\le n\).
The Lean certificate now verifies this restriction on every rank it uses.

For the analytic part put \(L=n+1,\ b\ge0\) and, for \(w_q>0\), set
\(z=\log w_q-L\log(1+e^{-b})\). We need
\(w_q z \le bLw_{q+1}\). It suffices to consider \(z>0\).
With an extra zero on \(C\) and an extra one on \(D\), the total rank is
at most \(L|D|\) by counting deletion edges. Summing the tangent bound
\(1+z-bj\le e^{z-bj}\) for all the ranks \(j\) of those codes gives
\[
        (|C|+|D|)(1+z) \le w_q + bL|D|.
\]
To absorb \(2a\) additional words it suffices that \(2(1+z)\le bL\).
Since \(w_q\le2^{n-1}\) and \(1+e^{-b}\ge2e^{-b/2}\), we have
\(z\le bL/2-2\log 2\). This proves the claim using \(2\log 2\ge1\).
The [entropy estimate](Entropy.md) now gives \(7n<20q\) whenever \(w_q\le2\).

## Why this bounds the potential

Suppose \(P_t<2^{q+1}\). The still pending \(M\) alone gives
\(2^{e_t(0)}\le P_t\), so \(e_t(0)\le q\). Every processed low word has
successor strictly below \(N e_t(0)\). This multiple was available, and
equality would require its visit at the cut itself because it is still
unseen. That is impossible at a low visit following a processed term.
If \(t=0\) there are no processed terms. Thus processed terms contribute
zero at layer \(q\), giving \(v_q\le\lceil P_t/2^q\rceil\le2\).
Taking \(q=\lfloor 7n/20\rfloor\) contradicts the preceding estimate.
