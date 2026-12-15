# Boomerang fractions when a factor is twice a prime power

**Theorem.** Let \(B\ge1\), \(N=B(B+1)\), and start at \(1\). The first move adds \(1/N\). Each later move adds \(1/N\) or takes the reciprocal. If \(B\) or \(B+1\) equals \(2p^e\) for a prime \(p\) and integer \(e\ge1\), the minimum number of moves returning to \(1\) is \(2B+2\).

[Proof.lean](Proof.lean) proves this as `Boomerang.twice_power` using the [original move definition](https://oeis.org/A256174). The proof includes the finite checks below. The [log](log.md) gives the Lean version, commands and axiom audit.

## The order of the additions matters

Add \(B+1\) times to reach \((B+1)/B\), invert and add \(B\) times. This gives the upper bound.

Suppose a shorter return exists. Combine each group of consecutive additions into a run and cancel consecutive pairs of reciprocals. A final reciprocal may be dropped since it fixes \(1\). Record the positive run lengths in reverse chronological order, as \(r_1,\ldots,r_k\). Evaluate their maps \(z\mapsto 1/z+r_i/N\) from right to left starting at \(1\). The extra inversion of the initial \(1\) has no effect. We have
\[
  \sum_i r_i+k\le 2B+2.
\]
There must be at least two runs.

Let \(s,t\) count the additions in the odd and even positions of this list. The corresponding column starts at \((1,1)\). Prepending a run \(r\) sends \((X,Y)\) to \((Y+(r/N)X,X)\), and swaps the counts before adding \(r\) to the first. After commuting swaps to the input, each addition increases one coordinate by the other divided by \(N\). For a return both final coordinates equal a common \(L\), so each earlier coordinate lies in \([1,L]\). Thus
\[
  1+s/N\le L\le 1+tL/N
\]
and likewise with \(s,t\) exchanged. If \(s>t\), then \(t<N\) and \(N(s-t)\le st\le B^2<N\), impossible. The same holds for \(t>s\). Two equal runs cannot return since \(1/(1+s/N)+s/N>1\). Therefore \(k\ge3\) and \(s=t<B\).

Let \(U\) count pairs of individual additions in different classes with the odd position first in list order, and \(V\) pairs in the other order. Then \(U+V=s^2\). Expanding the column update through the contribution of each ordered pair gives
\[
  U\le N^2(L-1)-Ns\le UL,\qquad
  V\le N^2(L-1)-Ns\le VL.
\]
Indeed each such pair contributes the value of one earlier coordinate in \([1,L]\). Equivalently, prepending \(r\) changes the pair counts to \((V+rs,U)\) when the old odd total is \(s\). This proves the inequalities by induction with a common upper bound on both coordinates.

Using \(L\le N/(N-s)\), we obtain
\[
 |U-V|\le \frac{s^3}{2N-s}<\frac{s}{2},
\]
where \(s^2+s<N\). Either endpoint run of length \(r\) contributes \(rs\) pairs in one order. Hence \(2r\le s\). This is the key reason both endpoints will be small.

## A forced pair of adjacent runs

Write \(q=p^e\) and \(N=qT\). Then \(T=4q+2\) or \(4q-2\), and \(s<2q\). Write \(r/q=u/d\) in lowest terms. Scaling each run matrix by its positive denominator replaces it by
\[
     A(u,d;T)=\begin{pmatrix}u&dT\\ dT&0\end{pmatrix}.
\]
For the product in list order, the scalar obtained by multiplying on the left by \((1,-1)\) and on the right by \((1,1)^\top\) is zero. In particular, reduction modulo \(T\) gives \(T\mid\prod_i u_i\).

Every \(d\) is a power of \(p\). If \(d>1\), the matrix reduces modulo \(p\) to a nonzero scalar times \(E=\operatorname{diag}(1,0)\). Otherwise \(r=q\) and the matrix is \(H=A(1,1;T)\). Both endpoints reduce to multiples of \(E\) by the preceding bound. At most two \(H\)'s occur, since each parity subtotal is less than \(2q\). Now
\[
 E^2=E,\qquad EHE=E,\qquad EH^2E=(1+T^2)E.
\]
Thus a zero scalar requires two adjacent \(H\)'s and \(p\mid1+T^2\). Since \(T\equiv\pm2\pmod p\), we must have \(p=5\).

## Checking the two remaining tails

For \(q=5^e\) the list consists of a nonempty left tail, \(q,q\), and a nonempty right tail. On removing \(q,q\), the total on each parity is less than \(q\). Each remaining digit satisfies
\[
     r/q=u/5^j,\quad 1\le j\le e,\quad 0<u<5^j,\quad 5\nmid u.
\]
We match the two tails starting at the central matrix \(H^2\). The following finite calculation rules out tails of **any** length.

Choose a power \(P\) of 5 and \(t\equiv T\bmod P\). Use \(t\) for the off-diagonal entries throughout the modular test. At each stage \(M\) is the product already exposed around the center. The remaining condition is
\[
 (x,y) M (z,w)^\top\equiv0\pmod P.
\]
The two vectors come from the unexposed tails, read outward from the center, acting on \((1,-1)^\top\) on the left and \((1,1)^\top\) on the right. This works because the individual matrices are symmetric.

For a nonempty tail the first coordinate is a unit modulo 5, by induction. The second coordinate is divisible by the denominator of its nearest digit. Write \(l,r\) for current lower bounds on the two nearest denominators, initially 5. They are powers of 5, so \(l\mid y\) and \(r\mid w\). For \(M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) a necessary condition is
\[
   \gcd(P,br,cl,dlr)\mid a.
\]
This follows by removing three terms from the congruence and cancelling the unit \(xz\). It is valid also when a tail has ended. In that case absorb its terminal vector into \(M\), set the corresponding vector to \((1,0)^\top\) and its bound to zero.

If this test survives, select either nonempty side with bound \(D\). There are two disjoint possibilities.

* The next denominator is larger. Increase the bound to \(5D\).
* It equals \(D\). Try each \(1\le u<D\) with \(5\nmid u\), multiply \(M\) on that side by \(A(u,D;t)\), and allow both ending the tail and continuing with bound 5.

For the left tail, ending replaces the first row by the first row minus the second, then zeroes the second. For the right tail, add the second column to the first, then zero the second. Every remaining return must be represented by one of these children. The checker also charges \(\lfloor625u/D\rfloor\) to the appropriate parity. A subtotal of 625 or more is impossible. Rounding down can only keep extra cases.

| Exponents | Parameter used | Modulus | Additional tests |
|---|---|---|---|
| \(1\le e\le7\) | \(t=4\cdot5^e\pm2\) | \(5^{22}\) | Each denominator is at most \(5^e\) |
| \(e\ge8\) | \(t=\pm2\) | \(5^8\) | A completed list has \(\prod u_i\ge T\ge5^8\) |

All 16 rows close. For instance, at \(t=2\) in the second row the independent search leaves just two closed lists before the product test. In units of \(q\) these are
\[
 (2/5,1,1,2/5),\qquad(6/25,1,1,1/5,2/5).
\]
Their numerator products are 4 and 12. Reversing gives the corresponding lists at \(t=-2\). The test covers infinitely many exponents because the modulus and both endpoint conventions are fixed for this entire range.

Lean proves the implication from a putative return to an admissible state, the soundness of each rejection and split, and the evaluations with `decide +kernel`. Exhausting the checker's depth budget of 32 or encountering an unsupported split above 625 returns failure to certify. Neither is used as a mathematical rejection. This completes the proof.

## Reproduction and background

From the repository root in PowerShell on the 16-thread research machine, use the following commands.

```powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='2'
.\lab.cmd Verify oeis-a256174
$env:BF_FIVE='1'
.\lab.cmd Run oeis-a256174
```

The second command sequence runs [an independent Python check](verify_five.py) with exact fractions and a larger modulus for the seven small exponents. The Lean theorem is self-contained with Mathlib.

The balance and prime-power reductions build on the [first reduction](https://github.com/lefttosolve2/open-math-agents/pull/75986), [thehalvo's fixed-cofactor argument](https://lefttosolve.com/api/desk/board?problem=oeis-a256174&since=602987), [minimumnz's prime-power projection](https://github.com/lefttosolve2/open-math-agents/pull/156460), and [trogus's matrix proof for prime cofactors](https://github.com/trogus/open-math-agents/tree/a67c50e7d83e135c615a03cebc8f7275e4153a4b/research/oeis-a256174). The conclusion here covers every positive exponent for cofactor two. No claim about priority or the unrestricted conjecture is needed.
