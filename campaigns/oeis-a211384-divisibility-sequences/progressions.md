# Uniform growth from primes in short progressions

Let \(A\) denote [A211384](problem.md). There are absolute constants
\(\alpha,c>0\) such that, for sufficiently large \(m\) and all sufficiently
large primes \(p\le m^\alpha\),
\[
              A(50pm)\ \ge\ \lfloor p/10\rfloor A(p)A(m).      \tag{1}
\]
In particular, for every sufficiently large \(n\),
\[
                       A(n)\ \ge\ n^{c\log\log n}.              \tag{2}
\]
This strengthens the [earlier rate](growth-rate.md). All logarithms are
natural. The argument only needs strict increase, index divisibility,
\(A(2)=3\) and unit increments at odd prime indices.

**Evidence.** This is an informal proof. The finite step
**growth_grid** in [Proof.lean](Proof.lean) assumes the existence of
specified primes. The analytic input supplying those primes and the
induction yielding (2) are outside Lean. Even rapid growth does not
determine the residues needed in the [unit-jump conjecture](problem.md).

## The finite prime assumption

Let \(p\ge100\) and \(2p<q\le21p/10\) be primes, and \(m\ge1\)
an integer. For each \(k=p,q\), make the following assumption.
For every integer \(L\) between \(40pm\) and \(47pm\), inclusive,
there is a prime \(t\ge3\) with
\[
 k(k-1)\mid t-1,\qquad L\le(k-1)t\le L+m.                      \tag{3}
\]
The primes for different intervals may be chosen independently.
Write \(P=A(p)\) and \(Q=A(q)\). Since \(3=A(2)\mid A(p-1)=P-1\),
both 3 and \(P\) divide \(A(2p)\) and are coprime. Thus
\(Q-1=A(q-1)\ge A(2p)\ge3P\).

Suppose (1) fails, and put \(H=\lfloor p/10\rfloor\). The \(H\)
successive intervals
\[
  [L,L+64m],\qquad L=40pm+64jm,\quad 0\le j<H
\]
end before \(50pm\). On at least one, the increase of \(A\) is
strictly less than \(P A(m)\), by summing the increases. Fix that \(L\).
We have \(L+34m\le47pm\).

For a prime from (3) call \([(k-1)t,kt]\) a step. Use (3) to choose
four steps as follows.

| \(k\) | Range for the left endpoint | Length \(t\) |
| --- | --- | --- |
| \(p\) | \([L+m,L+2m]\) | \([m,48m]\) |
| \(q\) | \([L,L+m]\) | \([19m,25m]\) |
| \(q\) | \([L+17m,L+18m]\) | \([19m,25m]\) |
| \(q\) | \([L+34m,L+35m]\) | \([19m,25m]\) |

For the lengths, divide by \(k-1\) and use \(47p+1\le48(p-1)\),
\(19(q-1)\le40p\) and \(47p+1\le25(q-1)\). All four steps lie in
the chosen interval. The three \(q\)-steps overlap successively, start
no later than the \(p\)-step and reach at least \(L+53m\). The \(p\)-step
ends by \(L+50m\).

## Each step has a forced ratio

Since both \(k\) and \(k-1\) divide \(t-1\), the terms at both
indices divide \(A(t)-1\). Each is coprime to \(A(t)\). Divisibility
along indices gives positive integers \(u,v\) such that
\[
 A(kt)=uA(k)A(t),\qquad A((k-1)t)=vA(k-1)A(t).
\]
Write \(B=A(k-1)=A(k)-1\). Failure of (1) and \(k\ge p,\ t\ge m\)
imply \(u<H\le k-1\le B\). If \(u<v\), then \(u(B+1)\le vB\),
contrary to strict increase. If \(u>v\), then
\(u(B+1)-vB\ge B+1\), so the step increases \(A\) by at least
\(A(k)A(t)\ge P A(m)\), also impossible. Thus \(u=v\).

The ratio on the \(p\)-step is \(P/(P-1)\) and each \(q\)-step has
ratio \(Q/(Q-1)\). Monotonicity and the covering above give
\[
 \frac{P}{P-1}\ \le\ \left(\frac{Q}{Q-1}\right)^3
 \ \le\ \left(1+\frac{1}{3P}\right)^3
 \ <\ \frac{P}{P-1}.
\]
The final inequality follows by expansion. This contradiction proves
(1) under (3).

## Obtaining the primes unconditionally

For all sufficiently large primes \(p\) the prime number theorem supplies
\(q\) in \((2p,21p/10]\). To obtain (3) uniformly, use Theorem 1.1
and condition (1.8) of Thorner and Zaman,
[Refinements to the prime number theorem for arithmetic progressions](https://arxiv.org/pdf/2108.10878)
(v2, pp. 1–3, [published in 2024](https://doi.org/10.1007/s00209-023-03414-3)).
Apply their estimate with residue 1 and
\[
        D=k(k-1),\qquad x=\frac{L+m}{k-1},\qquad h=\frac{m}{k-1}.
\]
Here \(D\) is their modulus and \(x\asymp m\) uniformly. For every
sufficiently small fixed \(\alpha>0\), \(p\le m^\alpha\) implies
\(h\ge x^{1-2\alpha}\) and \(D\le x^{3\alpha}\) once \(m\) is large.
With \(\epsilon=1/100\), take
\(2\alpha+(3/2)3\alpha < 1-32/37-\epsilon\). Thus (1.8)
ensures the hypothesis of the theorem even in the exceptional-zero case.

It matters that the error is relative to the positive main term including
the possible exceptional zero. In the exponential error in Theorem 1.1,
the denominator is \(\log D+o(\log x)\) uniformly here, since
\(\log(x/h)=O(\log x)\). The relative error is therefore bounded by
\(C_\epsilon\exp(-c_\epsilon/(4\alpha))\) for large enough \(m\).
Choose \(\alpha\) small enough that this is below \(1/2\).
The weighted prime sum is then positive. A prime from \((x-h,x]\)
in the required progression supplies (3), proving (1).

## Iteration

Fix \(0<\lambda<\alpha/(1+\alpha)\). For large \(n\) take a prime
\(n^\lambda<p\le2n^\lambda\) and \(m=\lfloor n/(50p)\rfloor\).
Then \(p\le m^\alpha\) eventually and both smaller arguments tend
to infinity. Put \(s=\log n,\ u=\log p,\ v=\log m\). We have
\(u=\lambda s+O(1)\), \(v=(1-\lambda)s+O(1)\) and \(u+v\le s\).
If \(E=-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)>0\), then
\[
 s\log s-u\log u-v\log v=Es+O(\log s),\qquad
 \log\lfloor p/10\rfloor=\lambda s+O(1).
\]
Choose \(0<c_0<\lambda/E\). For sufficiently large \(n\) the
second expression dominates \(c_0\) times the first. By (1) and
monotonicity, strong induction gives
\(\log A(n)\ge c_0s\log s-C s\) for all \(n\ge2\). Indeed choose
\(C\ge0\) for the finite initial range, then use \(u+v\le s\) to
absorb the two linear terms. All thresholds can be fixed before
choosing \(C\). Taking \(c=c_0/2\) proves (2).
