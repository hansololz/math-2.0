# Checking fixed gaps below B

**Combined range.** A shorter balanced four-run return would need \(s\ge60,000,001\) by [the primitive subtotal check](wide.md) and \(B-s\ge41\) by the calculation here. Thus **\(B\ge60,000,042\)**. Equivalently the exclusion holds through \(60,000,041\). A four-run word starting and ending with additions has length \(2s+3\), so any such shorter return would save at least \(2(B+1)-(2s+3)=2(B-s)-1\ge81\) moves.

**Informal proof with exact computations.** For every positive integer \(B\), there is no balanced four-run return at \(N=B(B+1)\) with \(1\le B-s\le40\). The lattice and progression enumerations agreed separately at every gap. Across 1,680 pairs \((t,L)\), no candidate passed the necessary congruence (2) below.

| Gap \(B-s\) | Candidates after the slope restriction | Passing (2) |
|---|---:|---:|
| 1–10 | 496,435 | 0 |
| 11–20 | 6,680,468 | 0 |
| 21–30 | 29,101,944 | 0 |
| 31–40 | 80,756,967 | 0 |
| **Total** | **117,035,814** | **0** |

The two methods share the polynomial construction and the sign checks that enclose the slope. The first used batches 1–25 and 26–40 and the replay used a single batch. Counts include the dyadic enlargement of the slope interval. These are candidate tuples \((t,L,s,E)\), so the same subtotal can appear more than once.

Use [the quartic bound](top-gap.md) with \(t=B-s,\ n=2t+1,\ c=t(t+1),\ L=x-y-2E\). The variables are \(T=1/s,\ z=E/s\). It suffices to check
\[
     -t\le L\le t,\qquad S_0=60000000<s\le U_0=(8n)^{104},
     \qquad |4E|<s .
\]
Indeed a primitive subtotal is at most \(s\), so [the earlier computation](wide.md) covers all smaller \(s\). We use the integral equation (2) of the quartic proof and its scaled forms \(f=0,\ M=2W\sqrt J\).

## Enclosing the possible slope

For \(1\le t\le100,\ 0\le T\le1/S_0,\ |z|\le1/3\),
\[
 g(z)=M/W-2\sqrt J,\qquad
 g'(z)=T-4P\frac{n+cT-2z-Tz^2}{W^2}
                -\frac{2T+4(2z+LT)}{\sqrt J}<0 .
\]
Indeed \(P\ge1,\ 0.99<W<1.01,\ J>1,\ n+cT-2z-Tz^2>2\), and the numerator of the last fraction has absolute value below 3. Thus if two trial slopes enclose a sign change of \(g\), every admissible slope lies between them.

The function `line` in [fixed_strip.py](fixed_strip.py) chooses integers \(A,B_0,D,C\) with \(D,C>0\) and tries
\[
           z_\pm=A/D+(B_0/D)T\ \pm C T^2.
\]
It uses bisection at \(T=0\) and a first derivative to suggest coefficients. The proof uses only the checks on the resulting integers.

1. Verify \(|z_\pm|<1/3\) throughout the interval by triangle inequality.
2. With \(a_i\) the coefficients of \(D^4 M(T,z_\pm)\), check
\(a_0>\sum_{i>0}\lceil |a_i|/S_0^i\rceil\).
3. With \(b_i\) the coefficients of \(D^4 f(T,z_\pm)\), check that \(b_2\) is positive for the lower trial and negative for the upper one, and that
\[
 |b_2|>|b_0|U_0^2+|b_1|U_0+
             \sum_{i>2}\lceil |b_i|/S_0^{i-2}\rceil.
\]
Divide by \(T^2\) to see the signs hold everywhere on \(1/U_0\le T\le1/S_0\). As \(M>0\) on these trials, the signs agree with those of \(g\). This proves
\[
                   |DE-As-B_0|\le CD/s .                       \tag{1}
\]

## Two enumerations

For \(Z=2^j\le s<2Z\) use the larger allowance \(H=\lfloor CD/Z\rfloor\). The first check uses the lattice of \((s,E)\). It constructs two columns \((q,p),(r,u)\), puts \(e=Dp-Aq,\ v=Du-Ar\), and checks \(|qv-re|=D\). Therefore the determinant of the original two columns is a unit. Every integer point is uniquely \((s,E)=m(q,p)+k(r,u)\), and
\[
               k(qv-re)=q(DE-As)-se.
\]
The right side ranges between explicit bounds using \(B_0-H\le DE-As\le B_0+H\) and \(Z\le s\le2Z-1\). For each \(k\), intersect the two intervals for \(m\) by exact integer division. This also works when \(e=0\) by testing \(kv\) directly.

The [replay](replay_strip.py) uses the same verified bands and a different enumeration. It chooses any coprime \(p,q\) with \(q>0\) and sets \(w=qE-ps\). Then
\[
         |Dw-(qA-pD)s-qB_0|\le qH.
\]
This first bounds \(w\), then cuts down the interval for \(s\). Within that interval enumerate \(s\equiv-p^{-1}w\bmod q\), using every \(s\) if \(q=1\). To count only points with \(|4E|<s\), use
\[
 |E/s-A/D|\le |B_0|/(Ds)+2C/s^2 .
\]
The code checks that even the larger interval using \(s=S_0+1\) lies entirely inside or entirely outside \((-1/4,1/4)\).

## Screening the candidates

The necessity of the congruence below and the squared quartic used in the search are Lean-verified as `Boomerang.Four.strip_screen` in [Proof.lean](Proof.lean).

Reducing (2) of the quartic proof modulo \(s\) gives
\[
                   s\mid E[n^2 E+2c(L-2c)] .                  \tag{2}
\]
The replay first multiplies by \(q^2\) and replaces \(qE\) by \(w\). If this relaxed test passes it recovers \(E\) and checks (2) directly. A surviving point would require further examination. Both routines use arbitrary-precision integers. They compare their enumerations with small direct loops before the main runs.

## Direct certificates for gaps one and two

There is a second argument for the unbounded range at \(t=1,2\) that avoids the resultant estimate. It also gives smaller thresholds at \(t=3,4\).

For each of the 24 pairs \((t,L)\) up to \(t=4\), the file `top-{t}-{L}-10-3.json` contains the two indices, \(m=10,\ b=3\) and a list of triples \((i,j,v)\) encoding the multiplier \(R=\sum v T^i z^j\). The [generator](fixed_top.py) uses a rational nullspace and lattice reduction to find small coefficients. The [verifier](verify_top.py) independently expands \(f\) and checks
\[
             fR=Q+T^{m+b}H,\qquad \deg Q\le m,\quad Q,H\ne0 .
\]
Write \(D_0\) for the gcd of the coefficients of \(Q\), and \(a_{ij}\) for the coefficients of \(H\). It checks an integer threshold \(S_1\) with
\[
      \sum_{i,j}|a_{ij}| S_1^{-i}4^{-j}<D_0 S_1^b .
\]
Thus for \(s\ge S_1\), the integer \(s^m Q(1/s,E/s)\) is divisible by \(D_0\) and has absolute value below \(D_0\). It must be zero and therefore \(H=0\).

To exclude a common zero of \(H,f\), bisect \([-1/4,1/4]\) into rational intervals. For each interval with center \(u\) and radius \(\delta\), at least one polynomial \(p=\sum c_{ij}T^i z^j\) passes
\[
 |p(0,u)|>\delta\sum_{j\ge1} j|c_{0j}|4^{1-j}+
            \sum_{i\ge1,j\ge0}|c_{ij}|S_1^{-i}4^{-j}.
\]
The first sum bounds variation in \(z\) by the derivative. The largest thresholds by gap are 60,000,000 for gaps one and two, 480,000,000 for gap three and 7,680,000,000 for gap four. At most 14 bisections were needed along any branch.

## Reproduction

Use separate shells at the project root with the [common affinity setup](range271.md#reproduction). In each, set the indicated variables and run `.\lab.cmd Run oeis-a256174`. Require the completion message and a zero exit status. The optional generator replaces the 24 local JSON files.

| Task | Variables |
|---|---|
| Primary enumeration | `BF_STRIP=40` |
| Progression replay | `BF_REPLAY_STRIP=40` |
| Direct certificate check | `BF_VERIFY_TOP=4` |
| Optional regeneration | `BF_FIRST_TOP=1 BF_TOP=4 BF_ORDER=3 BF_MINORDER=3 BF_MARGIN=7 BF_TOP_SAVE=1` |

For the first two tasks the optional variable `BF_FIRST_TOP` sets the first gap, inclusive.
