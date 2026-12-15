# Necessary congruences along a prefix

Use the [finite check](finite.md) to fix a multiplier \(L\) and a range \(k_0\le k\le k_1\) for the length. Write \(N=p^e T\), with \(p\) prime and \(p\nmid T\). For a nonzero signed exponent \(n_p\) of \(L\), put \(z=|n_p|\) and \(d=ek-z\). Read the digits in chronological order starting with \((1,1)\) if \(n_p>0\). If \(n_p<0\), read them in reverse chronological order starting with \((1,-1)\). Use the raw recurrence
\[
 (x_0,y_0)=(1,\operatorname{sign}(n_p)),\qquad
 (x_{j+1},y_{j+1})=(r_{j+1}x_j+Ny_j,Nx_j).
\]

For every \(0\le j<k\) it is necessary that
\[
 p^{q_j}\mid x_j,\qquad q_j=\max(0,2ej+e-d).
\]

**Proof.** In the positive direction the final vector is \(N^kL(1,1)\). The reversed product is the transpose because the digit matrices are symmetric. It acts on the orthogonal line through \((1,-1)\) by the complementary eigenvalue, namely \((-1)^kN^k/L\). In either chosen direction the final coordinates are divisible by \(p^{ek+z}\). Applying the adjugate of any remaining digit matrix costs at most \(2e\) powers since its determinant is \(-N^2\). At step \(j+1\) the bottom coordinate \(Nx_j\) therefore has valuation at least \(ek+z-2e(k-j-1)\). Subtract \(e\). In particular a single bound with \(d=ek_1-z\) applies to all lengths up to \(k_1\), and it can be used through \(j=k_0-1\).

The formal versions are in [Proof.lean](Proof.lean) under `Boomerang.Projection.Cyclic`. The theorem `dual_gain` treats the reversed product under an integer equation for the signed exponent. The theorem `gain_prefix` uses the final image of the oriented starting vector. The specialized `prefix243` takes the rational returning fold and the equation at 13. The enumeration itself is separate.

## Two ways to check prefixes

1. **Raw continuants.** Store \(U=x_j\) and \(V=Ny_j\). Given the modulus \(m=p^{q_{j+1}}\), retain every positive digit \(r\) satisfying \(rU+V\equiv0\bmod m\). Divide the congruence by \(\gcd(U,m)\) when possible, then use the inverse of the reduced coefficient. Update \((U,V)\) to \((rU+V,N^2U)\).
2. **Primitive pairs.** At a step from a pair primitive at \(p\), divide both updated coordinates by the largest common power \(p^c\). The adjugate gives \(0\le c\le2e\). Hence the total loss \(\sum(2e-c)\) at a return must be \(d\). The partial sums never decrease. Use \(ek_1-z\) as an upper bound on each.

For \(e=1\), a unit top followed by a light (a digit not divisible by \(p\)) costs two units of loss and again gives unit top, with nonunit bottom. A unit top cannot gain, so this choice needs at least three units if another digit must follow. These tests suffice for the two algorithms in [prefix285.py](prefix285.py). See [the counts at 285](case285.md).

## The last multiplier at \(B=272\)

Here \(N=74256\), \(s=243\), \(p=13\), \(e=1\), \(z=50\), \(51\le k\le60\). The [input data](box-201-300.jsonl) have \(D_3=4428714\), \(E=2s^3-6D_3=2125530\), \(|d_2|\le13\). In the path notation let \(w\) denote the current height and \(E_0\) the energy spent. Then \(E_0+|w|^3\le E\) by the unit-speed return to zero, and \(2|w|^3\le E\) at every height. Thus \(|w|\le102\). A run from \(b\) to \(b+r\), with sign oriented upwards, costs at least
\[
 |b|^3+(b+r)^3-b^3+|b+r|^3
 \ \ge\ 2\big(\max(-b,0)^3+\max(b+r,0)^3\big)\ \ge\ r^3/2
\]
including the travel before and after it. Hence \(r<169\). The formal results `length243` and `first_two243` use these size hypotheses. The first gives \(k\ge52\). The second shows that for \(k\le53\), the initial two chronological digits are multiples of 13 with total at least 52, assuming also the height bound after three digits.

### Primitive search

[Gain13.cs](Gain13.cs) starts at \((1,1)\). It uses the remaining loss budget \(D\), initially \(k-50\). At a unit top a light is impossible if \(D\le3\) and two further steps follow it. In fact, after the drop, a high \(r=13h\) gives a unit top after normalization since \(13\nmid h\) and the prior bottom is divisible by 13. A light would drop again. With \(D=1\) and a unit top, the high must already align the top for the next gain, requiring \(h x+Ty\equiv0\bmod13\).

If \(13\mid x\) and \(D\le1\), loss one would leave a unit top with no budget and another step to take. So \(x/13\) must be a unit, and \(r(x/13)+Ty\) must vanish modulo 13. With \(D=0\) the next top must also be divisible by 13 after normalization, forcing the same congruence modulo 169. There is at most one such positive digit below 169. The search reports an error on reaching \(k-2\) steps, so these look-ahead requirements do not discard a final step.

The residue calculation begins with precision \(13^{12}\), losing \(c\) digits of precision at each division by \(13^c\). Rebuild from the raw word with exact integers before working with less than three digits of precision. The common factor divided out by step \(j\) is \(13^{2j-(k-50-D)}\). The largest ordinary update is below \((74256+169)13^{12}<2^{63}\).

For the optional `BF_LIMBS=2` mode use two words in base \(Q=13^{12}\) for each coordinate. First multiply and add the low words, carrying their quotients by \(Q\) into the high words. If the common divisor is \(f=13^c\), the new low word is the old low remainder divided by \(f\) plus \(Q/f\) times the high word modulo \(f\). Once fewer than three digits remain in the high words, discard them and use the twelve exact low digits until another refill is needed. The extra carry is at most \(74256+169\).

The additional area check uses twice the area \(A_0\) accumulated so far and the remaining time \(R\). The path from \(w\) to zero must cover every intervening height at least once. Deduct these traversals, which take time \(|w|\), twice area \(w|w|\) and energy \(|w|^3\). On the rest apply Cauchy–Schwarz with \(|2\int w|\le26\) for the complete word. Necessarily
\[
 3\max(0,\big|A_0+w|w|\big|-26)^2 \le
 4(R-|w|)(E-E_0-|w|^3).
\]
Changing both signs of height and area after a run preserves the test. Both sides of this comparison fit signed 64-bit arithmetic.

### Raw independent search

[audit13.py](audit13.py) uses no primitive pairs, no area bound, and the weaker digit limit 204 from \(r^3\le4E\). Both searches track parity totals and reserve one unit for each remaining run of the relevant parity. The raw check constructs all two-digit starts using Python integers. Each further stage uses \(U,V\) modulo \(13^{64}\), in eight base-\(13^8\) limbs. Both values are divisible by \(13^{q_j}\) since \(q_j-q_{j-1}\le2\). Divide the low part by this common power for the congruence only. The next one or two base-13 digits suffice, reading into the following limb when necessary. The update retains the raw values. A carry plus a limb product fits unsigned 64 bits since \((N^2+206)13^8<2^{63}\).

The code stops with an error if any prefix reaches length 32. All exponents tested are at most 64. For every possible pair of residues a table checks the digit progression against direct trial of all 204 digits. A device output counter cannot exceed \(204\cdot12000000<2^{32}\). On a buffer overflow the whole group is discarded and recomputed in disjoint smaller groups. For \(51\le k\le55\) compare every depth count to an independent full-integer enumeration.

### Reproduction

Run [the project launcher](range271.md#reproduction) from fresh PowerShell shells. Use `BF_GAIN13=60 BF_SEC=3000` on mask 3 and `BF_AUDIT13=60 BF_SEC=900` on mask 12. The latter requires the local CUDA setup described in [the four-run search](wide.md). Both programs accept `BF_FROM` to set the initial length. Check the final completed ranges as well as the exit status.

## Completed prefix searches at 272

The two calculations use different necessary conditions, so their counts need not agree. Each counts the empty prefix once. Every search ends strictly before the required run count. In particular at 60 the raw enumeration still has two prefixes of length 23, and none of length 24.

| Required runs | Primitive prefixes | Greatest length | Raw prefixes | Greatest length |
|---:|---:|---:|---:|---:|
| 51 | 1 | 0 | 1 | 0 |
| 52 | 18 | 7 | 23 | 7 |
| 53 | 241 | 9 | 464 | 10 |
| 54 | 4,761 | 10 | 8,168 | 11 |
| 55 | 60,173 | 13 | 125,647 | 13 |
| 56 | 782,697 | 14 | 1,761,861 | 15 |
| 57 | 9,218,438 | 18 | 22,856,090 | 18 |
| 58 | 102,964,545 | 19 | 275,317,951 | 19 |
| 59 | 1,078,444,914 | 20 | 3,086,756,038 | 21 |
| 60 | 10,737,528,872 | 23 | 32,583,123,162 | 23 |
