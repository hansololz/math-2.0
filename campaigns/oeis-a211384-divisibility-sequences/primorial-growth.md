# A sharper upper bound from the product of distinct primes

Let \(A\) be [A211384](problem.md). Write \(P_i\) for the product
of the first \(i\) primes, including 2, with \(P_0=1\). For \(y\ge0\)
let \(i=i(y)\) be largest with \(P_i\le e^y\). Use just the odd primes
among the first \(i\) primes to define \(s(y)\) by
\[
        \sum_{3\le p\le p_i,\ p\ {\rm prime}}p^{-s(y)}=1.
\]
Set \(s(y)=1\) instead whenever the sum at 1 is at most 1, including
the empty sum. Define
\[
  I(y)=\int_0^y s(v)\,dv,\qquad
  \Phi(x)=\exp I(\log x)\quad(x\ge1).
\]
This integral is a finite sum over intervals between logarithms of
successive primorials. The following bounds are informal proofs,
using the earlier [product inequality for the recurrence](upper-growth.md)
and the prime number theorem.
\[
                  \boxed{\log A(n)\ll \Phi(n).}                 \tag{1}
\]
The implicit constant is absolute. The earlier explicit estimates
remain available for numerical work. Put
\[
 \sum_{p\ge3}p^{-\sigma}=1,\qquad
 \mu=\sum_{p\ge3}(\log p)p^{-\sigma},\qquad
 C_*=\frac{1}{(\sigma-1)(2-\sigma)\mu},
\]
where both sums run over odd primes. Then \(1.224<\sigma<1.225\)
by the [rational checks](upper-growth.md#rational-checks) and
\[
 \Phi(x)= x^\sigma
 \exp\left(-(C_*+o(1))
           \frac{(\log x)^{2-\sigma}}{\log\log x}\right).       \tag{2}
\]
The improvement over \(x^\sigma\) exceeds any fixed power of
\(\log x\) eventually. The order of the upper bound (1) is sharp
for the local inequalities used below. This last assertion concerns
the **inequalities**. There is no matching lower bound here for
the actual divisibility sequence.

## The exponent and its integral

The step function \(s\) is nondecreasing and tends to \(\sigma\)
by convergence of the prime sums above 1. For large \(y\), its
cutoff prime \(z=p_{i(y)}\) satisfies \(z\sim y\). Indeed
\(\vartheta(z)\le y<\vartheta(p_{i+1})\), with
\(\vartheta(x)=\sum_{p\le x}\log p\sim x\) by the prime number
theorem, which also gives \(p_{i+1}/p_i\to1\).
For the analytic input see [Dusart, Theorem 5.2, p. 4](https://arxiv.org/pdf/1002.0442#page=4)
(accessed 2026-12-18 UTC). Only the asymptotic is needed.

Partial summation using \(\pi(u)\sim u/\log u\) gives
\[
 \sum_{p>z} p^{-\sigma}
 =-\pi(z)z^{-\sigma}+\sigma\int_z^\infty\pi(u)u^{-1-\sigma}\,du
 \sim\frac{z^{1-\sigma}}{(\sigma-1)\log z}.
\]
For example the integral with \(\pi(u)\) replaced by \(u/\log u\)
is asymptotic to \(z^{1-\sigma}/((\sigma-1)\log z)\) by
differentiation. The derivative in magnitude of the truncated
odd-prime sum between \(s(y)\) and \(\sigma\) tends to \(\mu\),
by domination with \((\log p)p^{-\tau}\) for any fixed
\(1<\tau<\sigma\) once \(y\) is large. The mean value theorem gives
\[
  \sigma-s(y)\sim \frac{y^{1-\sigma}}{(\sigma-1)\mu\log y}.
\]
Integrating gives (2), again by differentiating the proposed
equivalent for the integral.

## Moving the cutoff slightly does not change the order

For large \(u\) use
\[
 s_+(u)=s(u+4\log u)+u^{-2},\qquad
 s_-(u)=s(u-4\log u)-u^{-2}.
\]
Use the constant 1 below a fixed large threshold, including at
negative \(u\), so that both functions lie between 1 and 2 everywhere.
Define \(g_\pm(x)=\exp(\int_0^{\log x}s_\pm(u)\,du)\) for \(x>0\).
Both \(g_\pm\) are comparable to \(\Phi\) on \([1,\infty)\).

To see this, each upward jump of \(s\) at \(v\) affects
\(s(u+4\log u)-s(u-4\log u)\) for a set of \(u\) of length
\(O(\log v)\) at large \(v\). Such \(u\) lie between \(v/2\) and
\(2v\), hence within \(4\log(2v)\) of \(v\). The total jump size for
\(2^j\le v<2^{j+1}\) is at most \(\sigma-s(2^{j-1})\).
The sum of these bounds times \(O(j)\) converges by the last
asymptotic. The perturbation \(u^{-2}\) is integrable too. Thus
both integrated exponents differ from \(I\) by bounded amounts.
For fixed \(a\ge1\), \(g_\pm(x/a)/g_\pm(x)\to a^{-\sigma}\).
For \(1\le a\le x\) the ratio is bounded by \(C_\tau a^{-\tau}\)
since each slope eventually exceeds \(\tau\).

## Upper estimate

Put \(F(x)=\log A(\lfloor x\rfloor)\) for \(x\ge1\), zero below 1,
and \(G(x)=F(x)-F(x/2)\). We prove \(G(n)\le K g_+(n)\) for an
absolute \(K\ge1\) by strong induction, absorbing a fixed initial
range into \(K\). For real arguments below \(n\) this applies by
taking integer parts since \(G(x)=G(\lfloor x\rfloor)\).

Take \(2\le m\le n\) with the largest proper-divisor modulus
through \(n\), and \(a\) its least prime factor. As proved in
[the dyadic argument](upper-growth.md#dyadic-increments),
\[
 G(n)\le\log(n+1)+
       \sum_{\substack{p\mid m\\p>a,\ p\ {\rm prime}}}
                    \left(F(m/p)-F(m/(ap))\right).              \tag{3}
\]
Here the anchor term \(A(m/a)\) covers at least \(A(m/(ap))\)
in its overlap with \(A(m/p)\) for each other prime \(p\).

Suppose \(a=2\), and let \(y=\log n\). The sum is over
\(G(m/p)\). Its inductive bound is at most
\(K\sum_{3\le p\le p_{i(y)}}g_+(n/p)\) over odd primes.
Indeed \(m\le n\) cannot contain more distinct primes than \(i(y)\),
and the smallest odd primes maximize the sum since \(g_+\) increases.
For each such prime, on \(y-\log p\le u\le y\) we have
\(u+4\log u\ge y\) for large \(y\), since \(p\le(1+o(1))y\).
Thus
\[
 \sum_{3\le p\le p_{i(y)}}\frac{g_+(n/p)}{g_+(n)}
      \le \sum_{3\le p\le p_{i(y)}}p^{-s(y)-y^{-2}}
      \le 3^{-y^{-2}}\le 1-c/y^2                               \tag{4}
\]
for an absolute \(c>0\). This saving absorbs \(\log(n+1)\)
because \(g_+(n)\ge n\).

For odd \(a\) use the same interval coverings as in
[the odd case](upper-growth.md#when-the-least-prime-is-odd).
For \(a=3\) the 160 starts \(u\) cover the primes through 512
with multiplicities, and larger primes use starts \(p,2p\).
For \(a=5\) use \(p,2p,4p\) for every \(p>5\).
For \(a\ge7\) use all \(2^jp\), \(p>7\), \(j\ge0\), thus
bounding \(F(m/p)\) alone. Here each start \(u\) costs at most
\(K g_+(n/u)\), or zero if \(u>n\). Dividing by \(K g_+(n)\),
the respective upper sums tend to the same costs as for \(x^\sigma\),
by the domination \(C_\tau u^{-\tau}\) on each list. All three
limits are below \(0.994\) by the earlier rational checks.
This leaves a fixed positive margin in (3) for all large \(n\).
The induction is complete. Finally
\(F(n)=\sum_{j\ge0}G(n/2^j)\le2K g_+(n)\) by the lower slope
bound 1. This proves (1).

## How much more could the local inequalities prove?

For a positive increasing sequence \(B\), define for every prime
\(b\mid n\)
\[
 U_b(n)=B(n/b)\prod_{\substack{p\mid n\\p\ne b,\ p\ {\rm prime}}}
                     \frac{B(n/p)}{B(n/(bp))}.
\]
The true recurrence has increment at most \(U_b(n)\) at every
\(n\ge3\). Among these upper bounds the least prime \(a\mid n\)
gives the smallest one. Indeed their common numerator is
\(\prod_{p\mid n} B(n/p)\), and in the denominators the common
term for \(a,b\) cancels, while \(B(n/(ap))\ge B(n/(bp))\) for
every other \(p\).

There exists a strictly increasing integer sequence \(B\) starting
at 1 and 3, with unit steps at all odd primes, such that
\[
      B(n)-B(n-1)\le U_b(n)\quad
       \text{for every prime }b\mid n\text{ and all large }n,
      \qquad \log B(n)\asymp\Phi(n).                            \tag{5}
\]
No index divisibility is imposed on this comparison sequence.

Write \(g=g_-\) and \(f(x)=\sum_{j\ge0}g(x/2^j)\), which lies between
\(g(x)\) and \(2g(x)\). Thus \(f(x)-f(x/2)=g(x)\). For a large
integer \(n\), put \(y=\log n,\ z=y-4\log y\) and call \(n\)
selected if \(P_{i(z)}\mid n\). Start this selection beyond a fixed
threshold so that every selected integer is even and composite.
There is a selected integer in \([n(1-y^{-4}),n]\) for every
sufficiently large \(n\). Indeed round down to a multiple of
\(P_{i(z)}\le n/y^4\). At the rounded integer the required product
divides \(P_{i(z)}\), by monotonicity of \(y-4\log y\) in this range.

With \(m\) the last selected integer through \(n\), take
\(B(n)=n+1+\lfloor\exp f(m)\rfloor\). Before the first selection
use \(B(1)=1,\ B(n)=n+1\) for \(n\ge2\). This gives strict increase
and unit steps outside the selections for \(n\ge3\). Since the
slopes defining \(g\) lie in \([1,2]\), \(f(m)\ge (m/n)^2 f(n)\).
The floor and the additive \(n+1\) affect the logarithm by \(o(1)\).
Consequently
\[
  \log B(n)=f(n)+O(f(n)y^{-4}),\qquad
  G_B(n):=\log B(n)-\log B(\lfloor n/2\rfloor)
          =g(n)(1+O(y^{-4})).
\]
Rounding \(n/2\) costs a relative \(O(1/n)\) by the same slope bound.

At a selected \(n\) use the odd primes through \(p_{i(z)}\).
For each such \(p\) and \(y-\log p\le u\le y\) we have
\(s_-(u)\le s(z)-y^{-2}\). Hence
\[
 \sum_{3\le p\le p_{i(z)}} G_B(n/p)
 \ \ge\ (1-O(y^{-4}))g(n)
               \sum_{3\le p\le p_{i(z)}}p^{-s(z)+y^{-2}}
 \ \ge\ (1-O(y^{-4}))g(n)3^{y^{-2}}>G_B(n).
\]
The error is uniform because \(p=O(y)\).
All \(n/p\) here are even, so this proves \(U_2(n)>B(n)\).
The anchor comparison gives every other required bound. At
unselected indices the increment 1 suffices since every factor
in \(U_b\) is at least 1. This proves (5). The comparison concerns
asymptotic bounds from those increment inequalities. It does not
show that the true recurrence grows this quickly.

## Consequence for jumps

If a prime \(p\mid n\) and \(A(n)=r^t\), then \(A(p)=r^{j_p}\)
and \(j_p\log r\ll\Phi(p)\). For any \(0<c<C_*\), the reciprocal
sum over mixed jumps with even one prime factor \(p\ge3\) satisfying
\[
  \log r\ \ge\ p^{\sigma-1}
        \exp\left(-c\frac{(\log p)^{2-\sigma}}{\log\log p}\right)
\]
is \(o(\log\log X)\) through \(X\), uniformly over the varying bases.
Indeed (2) makes \(j_p\le p/(\log p)^2\) for large \(p\) under this
hypothesis. Use the [small exponent estimate](small-exponents.md),
including the finitely many smaller primes via its marked-factor
bound. This conclusion still allows the fixed base 7 at arbitrarily
large indices.
