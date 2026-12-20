# Two uses of the growth bound for a pair of prime powers

Write \(A\) for [A211384](problem.md). Fix an integer \(h\ge1\),
\(\lambda>2^h\), a prime \(r\) and \(0<\alpha<h\). For \(i\ge1\)
let \(I_i=[\exp(\exp i),\exp(\exp(i+1)))\). Mark an interval
if it contains an odd prime \(q\) with
\[
   A(q)=r^j,\quad j\ge1,\qquad
   A(\lfloor\lambda q\rfloor)\le q^\alpha A(q).                 \tag{1}
\]
Among \(1\le i\le J\) the number of marked intervals is
\[
                        O_{\lambda,h,\alpha}(\log(2J)).         \tag{2}
\]
This improves the [previous estimate](windows.md) of \(O(J/\log J)\).
There is also a version approaching the limiting exponent. For
fixed \(K>0\), replace \(q^\alpha\) in (1) by
\[
              q^{h-1/(\log\log q)^K}.                          \tag{3}
\]
Then the count is \(O_{\lambda,h,K}((\log(2J))^2)\).
Both estimates are uniform in the chosen base. They concern one
base at a time. In particular they apply with \(h=2,\lambda=5,r=7\)
to a possible jump to \(7^t\) at \(5q\) by taking the multiplier
\(7^{t-j}\). They permit isolated examples and larger multipliers.

## The estimate at a single scale

Choose \(2<\mu<\min(3,\lambda^{1/h})\). There is a small fixed
\(\delta>0\) such that for odd primes \(d<e\le x^\delta\)
with \(A(d)\mid A(e)\) and all sufficiently large integers \(x\),
\[
 \frac{A(2\lfloor\mu x/2\rfloor)}{A(x)}
 \ \ge\ \min\left(A(d)+1,\frac{c x}{e^3\log x}\right).          \tag{4}
\]
Here \(e\) denotes the larger prime. The constants are independent
of \(d,e,x,r\). Indeed apply the
[finite inequality](common-bound.md#unbounded-common-factors) to
primes \(x<t\le\lfloor\mu x/2\rfloor\) in the reduced class
\(t\equiv1\bmod d,\ 2t\equiv1\bmod e\). Their number is
\(\gg_\mu x/((de)^{3/2}\log x)\).

For the uniformity, use Thorner and Zaman,
[Theorem 1.1 and (1.2), (1.7), (1.8)](https://arxiv.org/pdf/2108.10878),
v2 pp. 1–3, rechecked 2026-12-19 UTC. The upper endpoint \(z\)
is comparable to \(x\) and the length is a positive fixed fraction
of \(z\) up to rounding. Use their \(\epsilon=1/100\), length at
least \(z^{0.99}\) and modulus \(D=de\le z^{2\delta}\).
Take \(0.01+3\delta<1-32/37-0.01\). Their relative error is at most
\(C\exp(-c_1/(3\delta))\) for sufficiently large \(x\), since the
denominator in its exponent is \(\log D+o(\log z)\).
Shrink \(\delta\) so this is below half. Their exceptional factor
is \(\gg D^{-1/2}\) even in the case of a real exceptional zero.
The bound follows by dividing the weighted estimate by \(\log z\).

## Growth between two widely separated primes

Take \(\alpha/h<\gamma<1\). After decreasing \(\delta\) once
more, \(1-3\delta>\gamma\). The second input of (4) exceeds
\(x^\gamma\). Thus for \(f\) large and \(e\le f^{\delta/2}\)
we have
\[
                 \log A(f)\gg_\mu (\log d)(\log f).            \tag{5}
\]
In fact start at \(x=\lceil\sqrt f\rceil\), and iterate
\(x\mapsto2\lfloor\mu x/2\rfloor\) for
\(\lfloor\log(f/\lceil\sqrt f\rceil)/\log\mu\rfloor\) steps.
Every endpoint is at most \(f\). Each use of (4) gives a factor
at least \(d\) since \(d<e\le x^\delta\), \(\delta<\gamma\)
and \(A(d)\ge d\). There are \(\gg_\mu\log f\) steps.
This argument uses no separate lower bound for the global growth rate.

## Five primes suffice

Take \(B\) sufficiently large. Consider the integer indices in
\([B,3B/2)\). Choose a fixed integer \(L\) with
\(\exp(1-L)<\delta/2\). If five marked indices are separated
successively by at least \(L\), choose their primes in order
\(d<e<f<g<q\). Since all five terms are powers of \(r\),
\(A(d)\mid A(e)\) and \(A(f)\mid A(g)\). The spacing ensures
\(e\le f^{\delta/2}\) and \(g\le q^{\delta/2}\).
Consequently
\[
 \log A(f)\gg (\log d)(\log f)\ge\exp(2B),\qquad
 \log q\le\exp(3B/2+1).
\]
In particular \(A(f)>q\). Apply (4) to the pair \(f,g\) for
\(h\) steps starting at \(x=q\). At each step both inputs
exceed \(q^\gamma\), and the final endpoint is at most
\(\lfloor\lambda q\rfloor\). This contradicts (1).

Greedily taking the smallest remaining index and removing it and
the next \(L-1\) possible indices now gives at most \(4L\) marked
indices in this range. Summing over \(B=B_0(3/2)^k\) proves (2).
The proof only needs the same base within each of the pairs
\(d,e\) and \(f,g\). The last ratio test uses no base at \(q\).

## Approaching the endpoint

For (3) use a fixed \(\gamma=1/2\) in (5), and increase the
spacing to \(L_B=O_K(1+\log B)\) so that
\[
 \exp(1-L_B)\le\min(\delta/2,1/(12h(2B)^K)).
\]
The same argument gives \(A(f)>q\) and now
\(\log g\le\log q/(12h(\log\log q)^K)\) for large \(B\).
For \(q\le x\le\lambda q\), the logarithm of the second input
in (4) with \(e=g\) is at least
\[
 \log q-3\log g-\log\log(\lambda q)+\log c
   >\left(1-\frac1{h(\log\log q)^K}\right)\log q.
\]
The first input also exceeds this threshold after taking logs.
Multiplying the \(h\) bounds contradicts (3). Each range costs
\(O(1+\log B)\), giving the claimed sum.

## A weighted consequence

For primes in (1) or (3), and any \(\eta>0\),
\[
         \sum_{q\ge 16}\frac{1}{(\log q)^2(\log\log q)^\eta}
                         <\infty,                              \tag{6}
\]
where the sum is restricted to the indicated primes. In
\([Y,2Y)\), \(Y=2^b\), their distinct \(A(q)\) lie between
\(A(2Y)/(2Y)^h\) and \(A(2Y)\) since \(\lambda>2\).
There are \(O_h(\log Y)\) such powers of a single prime.
Summing \(O_h(1/b)\) over dyadic blocks meeting one \(I_i\)
costs \(O_h(1)\) since their indices \(b\) vary by a bounded
factor. Each range \([B,3B/2)\) thus contributes
\(O((1+\log B)B^{-\eta})\), summable over geometric \(B\).

This is a self-reviewed informal argument. The finite iteration
[pair_growth_chain](lean-audit.md#pair_growth_chain) and its use
with [two pairs](lean-audit.md#two_pair_growth) are verified locally
in Lean. The first bound multiplies the same factor over \(k\) steps.
The second uses that product to supply the size condition at \(f\).
Both require prime counts as inputs. The analytic estimates and the
asymptotic counting argument are outside Lean.
