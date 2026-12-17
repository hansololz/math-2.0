# Mixed prime powers and common factors

Let \(A\) denote [A211384](problem.md). Call \(n\ge2\) mixed if it has
at least two distinct prime factors. At least one of the following
conclusions holds.

1. All mixed \(n\) for which \(A(n)\) is a prime power lie, up to
   finitely many exceptions, in a finite union of families \(m p^k\)
   with \(m,p\) fixed and \(p\) prime. There are \(O(\log X)\) such
   indices up to \(X\).
2. For every fixed real \(\lambda>2\),
   \[
           \frac{A(\lfloor\lambda x\rfloor)}{A(x)}\to\infty
           \qquad(x\to\infty,\ x\in\mathbb N).
   \]

The conclusions can overlap. The first includes all possible
[counterexamples to H3](power-transfer.md). The second is a local
ratio statement that a global superpolynomial growth estimate alone
would not imply. We have not proved which case applies.

## Bounded common factors

Suppose for some integer \(B\ge1\) that
\[
       \gcd(d,e)=1\ \Longrightarrow\
       \gcd(A(d),A(e))\le B.                                     \tag{1}
\]
If \(A(n)\) is a prime power and \(d,e\) are coprime divisors of
\(n\) greater than 1, then \(A(d)\) and \(A(e)\) are powers of
the same prime. Their smaller value is their gcd. As \(A(s)\ge s\),
we get \(\min(d,e)\le B\).

If \(n>B!\), at least one exact prime power \(p^k\parallel n\) is
greater than \(B\). Otherwise all these pairwise coprime components
would divide \(B!\), and so would their product. For mixed \(n\)
take \(m=n/p^k\). Then
\[
          1<m\le B<p^k,\qquad \gcd(m,p)=1.
\]
For a fixed \(m\), at most one prime \(p\) can occur. Indeed if
\(mp^k\) and \(mq^j\) both satisfy the conditions with \(p\ne q\),
the two term values are powers of the same prime because both are
divisible by \(A(m)>1\). Hence \(A(p^k)\) and \(A(q^j)\) are also
powers of that prime, both exceeding \(B\). This contradicts (1).

For any positive integer \(J\) there are therefore at most
\((B-1)(J-1)\) such mixed indices in \(B!<n<2^J\). The pair \((m,k)\)
determines \(n\), and \(1\le k<J\). See **bounded_mixed_family**,
**bounded_base_unique** and **bounded_mixed_count** in
[Proof.lean](Proof.lean) for the formal conditional statements.

Another consequence of (1) is a uniform bound on the loss of distinct
prime factors, \(\omega(n)-\omega(A(n))=O_B(1)\). To see this, a prime
index \(p>B!\) satisfies \(A(p)>B!\). If all prime factors of \(A(p)\)
are at most \(B\), some prime power in \(A(p)\) must exceed \(B\).
For each fixed prime at most \(B\) this can happen at at most one
prime index by (1). Outside this finite list and the indices up to
\(B!\), choose a prime exceeding \(B\) dividing \(A(p)\). All choices
are distinct by (1) and those for \(p\mid n\) divide \(A(n)\).
This argument is informal.

## Unbounded common factors

Now suppose (1) fails for every \(B\). Choose coprime positive integers
\(d,e\) with \(G=\gcd(A(d),A(e))\) as large as desired. Interchange them
if necessary so \(e\) is odd. There is a reduced residue class modulo
\(de\) satisfying
\[
            t\equiv1\pmod d,\qquad 2t\equiv1\pmod e.
\]
The congruences are compatible by CRT and both residues are units.
For \(y\ge x\ge2\), let \(C\) count the primes \(x<t\le y\)
with \(d\mid2t-2,\ e\mid2t-1\). This count includes the class just
constructed. The [prime-step proof](ap-growth.md) gives
\[
        A(2y)\ge\min(G+1,C)A(x).
\]
Indeed \(A(2t-2),A(2t-1)\) are distinct multiples of \(G\) in
strictly increasing order, so the increase to \(A(2t)\) is at least
\(G+1\). The multiplier argument and summation then apply unchanged.
See **coprime_pair_growth** for the finite inequality in Lean.

Fix \(\lambda>2\) and put \(y=\lfloor\lambda x/2\rfloor\).
For this fixed modulus and reduced class, the prime number theorem
in arithmetic progressions gives \(C\to\infty\). For example,
[Bennett et al., Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)
gives a weighted count asymptotic to
\((\lambda/2-1)x/\varphi(de)\) in that class. Each prime contributes
at most \(\log y\). We may choose \(G>1\), so \(d,e>1\) and \(de\ge3\).
Thus for all sufficiently large \(x\),
\(A(\lfloor\lambda x\rfloor)\ge A(2y)\ge(G+1)A(x)\).
This proves the second conclusion. The CRT and asymptotic argument
are outside Lean. In particular the proof gives no limit at
\(\lambda=2\).
