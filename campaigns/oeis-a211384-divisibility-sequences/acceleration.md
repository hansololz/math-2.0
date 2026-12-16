# Why the terms eventually exceed every power

Write \(A\) for [A211384](https://oeis.org/A211384). The proof uses
strict increase on positive indices, \(d\mid n\Rightarrow A(d)\mid A(n)\),
\(A(1)=1,\ A(2)=3\), and the unit steps at odd primes. It does not
assume anything about which composites have unit steps.

For every fixed pair of natural numbers \(k,C\), eventually
\[
                    A(n)\ \ge\ Cn^k.
\]
The main estimate gives an extra factor in a product bound.

See also the [weighted series consequence](growth.md#convergent-series-for-the-actual-moduli)
and the [stronger estimate using primes in short progressions](progressions.md).

> For all sufficiently large primes \(p\), for every integer \(R\ge1\)
> with \(100R^2\le p\), and for all sufficiently large \(n\) depending
> on \(p,R\),
> \[
>                 A(12pn)\ \ge\ R\,A(p)A(n).                  \tag{1}
> \]

The local Lean 4.36.0 proofs in [Proof.lean](Proof.lean) are
`Lowell.growth_acceleration`, `Lowell.growth_fourth` and
`Lowell.growth_superpolynomial`. They use no numerical screen.

The central observation is that near a sufficiently flat part of the
sequence, divisibility would force an exact copy of the relative change
at a prime index. Two primes give incompatible requirements for these
copies. This proof uses finite intervals and the ordinary prime number
theorem. The [earlier argument](growth.md) used a limiting function.

## Two inputs

For fixed positive integers \(b<c\) every sufficiently large \(X\)
admits a prime in \((bX,cX]\), by the prime number theorem.
For fixed \(p\ge2\), we also have
\[
                      A(2pm)\ge A(p)A(m)
\]
for all sufficiently large \(m\), by the [prime-counting argument](growth.md#a-prime-counting-argument-for-cubic-growth).
Indeed the number of primes in \((m,2m]\) eventually exceeds \(A(p)\).
No uniformity in \(p\) is required.

Fix a prime \(p\) large enough to choose a prime \(q\) in \((2p,3p]\).
Both primes are odd and \(3p\) is composite, so \(q\le 3p-2\). Put
\(P=A(p)\) and \(Q=A(q)\). Since \(2\mid p-1\), the term \(A(p-1)\)
is divisible by 3, so \(P\equiv1\bmod3\). Both \(P\) and 3 divide
\(A(2p)\), whence
\[
                     Q-1=A(q-1)\ge A(2p)\ge 3P.              \tag{2}
\]

## The two incompatible comparisons

Put \(D=(p-1)(q-1)^3,\ F=p(q-1)^3,\ E=(p-1)q^3\).
Then \(D<F\le E\), since \(q-1\le3(p-1)\) and
\((1+1/(q-1))^3\ge1+3/(q-1)\).
Going from \(D\) to \(F\) takes one multiplication by \(p/(p-1)\).
Going from \(D\) to \(E\) takes three multiplications by \(q/(q-1)\).
Each intermediate value is an integer.

Suppose some positive integer \(y\) had the following property for
all four steps \(d\to e\) of these two paths, where \(e/d=k/(k-1)\).
\[
          \frac{A(ey)}{A(dy)}=\frac{A(k)}{A(k-1)}.           \tag{3}
\]
We would obtain
\[
 \frac{P}{P-1}=\frac{A(Fy)}{A(Dy)}
 \le\frac{A(Ey)}{A(Dy)}=\left(\frac{Q}{Q-1}\right)^3
 \le \left(1+\frac1{3P}\right)^3 < \frac{P}{P-1}.
\]
The last strict inequality follows by multiplying through by
\(27P^3(P-1)\) and expanding. This is impossible.

## How a slow increase would force (3)

Fix \(R\) as in (1). Let \(M=RP,\ H=2R^2,\ C_0=3pE\) and
\(J=(C_0+1)M^2+1\). These are constants independent of \(X\).
We first prove the stronger estimate with \(6p\) on the grid
\(n=2HDJX\), for all sufficiently large integers \(X\).

Suppose \(A(6pn)<M A(n)\). Then \(A(2n)<R A(n)\), since
\(A(6pn)\ge A(4pn)\ge P A(2n)\) by the second input. Among the
\(H\) adjacent intervals with endpoints \(iL,(i+1)L\), where
\(L=2DJX\) and \(H\le i<2H\), one satisfies
\[
              R\big(A((i+1)L)-A(iL)\big)< A(n).              \tag{4}
\]
Otherwise summing would contradict the bound on \(A(2n)\).

Fix such an \(i\), and put \(s=2iJ\). We have
\[
        iL=D sX\ \le E(s+J)X\ \le(i+1)L.
\]
For the last inequality it suffices that \((4H+1)(E-D)\le D\).
Indeed for \(u=q-1\ge2p\), \((u+1)^3-u^3\le7u^2\) and
\(7(4H+1)\le u\).

Now sum \(A(cjX)\) over \(0\le c\le C_0\), with the dummy value
\(A(0)=0\). The sum at \(j=s+J\) is at most
\((C_0+1)MA(n)\), since \(C_0(s+J)X\le6pn\).
It increases in \(j\). Telescoping over \(s\le j<s+J\), one step
has increase less than \(A(n)/M\). As each summand is nondecreasing,
for that \(j\) and \(y=jX\),
\[
        M\big(A(c(y+X))-A(cy)\big)<A(n)
                 \qquad (0\le c\le C_0).                     \tag{5}
\]

Take \(D\le d\le E\) and \(1\le k\le3p\). For every integer
\(m\in[dy,d(y+X)]\), the quotient \(A(km)/A(m)\) is an integer
at most \(M\). It is constant there. In fact the numerator varies by
less than \(A(n)\) and the denominator by less than \(A(n)/M\) by (5).
An increase of one or more in the quotient would increase the numerator
by at least \(A(n)\). A decrease of one or more would require the
denominator to grow by at least \(A(n)/M\) to keep the numerator
from falling.

The interval contains a prime and its predecessor for sufficiently large
\(X\). Apply the first input with \(b=dj,\ c=b+1\).
Only finitely many \(b\) can occur, bounded by \(E(4H+1)J\) before
\(X\) is chosen. Subtract the two identities for the common quotient
at this prime and its predecessor. The denominator changes by one.
Both numerators are divisible by \(A(k)\). Thus
\[
              A(kdy)/A(dy)\ \in\ A(k)\mathbb Z_{>0}.          \tag{6}
\]

For a step \(d\to e\) described above, \(kd=(k-1)e\), so (6) gives
two quotients with the same numerator. Write \(B=A(k-1)\),
\(U=A(dy),\ V=A(ey)\). We have
\[
            u(B+1)U=vBV,\qquad 0<vB<u(B+1)\le RP.
\]
Here \(u,v\) are integers and \(u\le R<B\), since \(B+1\ge P>R+1\).
If \(u<v\) then \(u(B+1)<vB\), a contradiction. If \(u>v\), the
difference \(u(B+1)-vB\) is at least \(P\). But (4) gives
\(R(V-U)<A(n)\le U\), hence
\[
       \big(u(B+1)-vB\big)U=vB(V-U)\le RP(V-U)<PU .
\]
Therefore \(u=v\), which proves (3). The contradiction proves the
grid estimate. Round an arbitrary large \(n\) up to the next multiple
\(n'\) of \(2HDJ\). Since \(n'\le2n\), monotonicity gives
\(A(12pn)\ge A(6pn')\ge RP A(n')\ge RP A(n)\), proving (1).

## Iteration

We prove by induction on \(k\) that \(A(n)^4\ge n^k\) eventually.
The case \(k=0\) is immediate. Choose \(R\) sufficiently large,
in particular at least \(100\) and \(4\cdot12^{k+1}\).
Bertrand's theorem gives a prime \(R^3<p\le2R^3\), so the induction
hypothesis applies at \(p\), and \(100R^2\le p\).
For \(K=12p\),
\[
       (R A(p))^4\ge R^4 p^k\ge 2K^{k+1}.
\]
Fix a positive \(L\) after which (1) holds. For \(K^jL\le n<K^{j+1}L\),
\[
 A(n)^4\ge (2K^{k+1})^j,\qquad
 n^{k+1}\le (KL)^{k+1}(K^{k+1})^j.
\]
Eventually \(2^j\ge(KL)^{k+1}\). This proves the induction step.
Taking the exponent \(4(k+1)\) proves \(A(n)\ge n^{k+1}\ge Cn^k\)
eventually for each fixed \(C\).

This rate places no restriction on a single predecessor residue
\(A(n-1)\bmod \operatorname{lcm}_{d\mid n,\,d<n} A(d)\).
The main conjecture remains a separate question.
