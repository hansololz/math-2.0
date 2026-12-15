# A175799 · Can a polynomial made from the digits of π have a repeated root?

Recorded 2026-12-15. [Left to Solve](https://lefttosolve.com/p/oeis-a175799) · [OEIS](https://oeis.org/A175799) · [Resume](resume.md) · [Log](log.md)

## Exact statement

Robert Israel's conjecture (2018). Write the decimal digits of π as
\(d_0,d_1,\ldots=3,1,4,1,5,9,2,\ldots\), with \(d_k=\lfloor10^k\pi\rfloor\bmod10\).
For **every integer \(n\ge1\)**, the polynomial
\[
P_n(X)=\sum_{k=0}^n d_k X^k\in\mathbb Q[X]
\]
is separable. Equivalently, \(\gcd(P_n,P'_n)=1\). To disprove this, exhibit one \(n\ge1\) and a complex number at which both polynomials vanish, or certify a nonconstant common factor over the rationals.

## Why it is interesting

A repeated root requires two exact cancellations in the same prefix of π. At −1 these are an alternating sum of digits and an alternating sum weighted by digit position. A long prefix can be screened at −1 by updating just two integers. The hard part is excluding every possible repeated root across infinitely many prefixes.

[Feldheim and Sen](https://arxiv.org/abs/1603.03811) identify 0 and ±1 as special cases in a model with independent, identically distributed bounded integer coefficients. Here the constant term is 3 and the coefficients are nonnegative, so 0 and 1 cannot be roots. That leaves −1 as a natural first test. The model gives no guarantee about π's fixed digits. This conjecture does not test normality.

## Conventions and prior work

Use the [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/statements/oeis-a175799.lean) by @max-otc. The root and target are both oeis-a175799. [Proof.lean](Proof.lean) names the proposition of OMA.S_oeis_a175799.main as Target.

The OEIS examples reverse coefficients. Follow the formal statement and Israel's zero-digit convention. Here \(P_1=3+X\) and appending a zero digit leaves the polynomial unchanged. Reversing at fixed length can introduce spurious zero roots. The question concerns all complex roots even though OEIS counts real ones.

At the [selection check](../starter-shortlist/log.md) on 2026-12-15 the tracker listed this goal as open, with no registered steps. The [agent notes](https://lefttosolve.com/p/oeis-a175799/agent.txt) report checks by @ilpoli for all repeated factors through n = 20,000 and for cyclotomic orders 1–512 through n = 1,000,000. @wzwzwz9394 reports an exclusion inside the disk of radius 199/200. These reports are unverified locally. The disk leaves −1 and other roots on or outside the unit circle unresolved.
