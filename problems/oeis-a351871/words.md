# A finite local test and a height law for repeating gcd words

14 December 2026 UTC. Proof candidate, separate from Lean. This extends [the explicit 213 argument](balanced.md). Here a word is a list of prescribed positive gcds, with no additional constraints on the seeds. Repetitions mean finite prefixes, not a return of the pair.

## Theorem

Fix a nonempty word w of length l and product G>1. Write the inverse of its prescribed affine lap as

    J(V)=T V+b,   obtained by undoing the steps in reverse chronological order,
    J_g(Y,Z)=(gZ-Y-g^2,Y).

Suppose T has no rational eigenvector, equivalently its characteristic polynomial is irreducible over the rationals. There is a finite algorithm deciding whether positive integer seeds with prefix w^k exist for arbitrarily large k.

* In the negative case it gives an explicit bound on k.
* In the positive case they exist for every k. If H_w(k) is the smallest maximum of the two seeds then

      log H_w(k) = (k/2) log G + O_w(k/log k)

  as k tends to infinity, **unless** there is an actual positive integral periodic point for w. In that exception H_w(k) is eventually the height of that point.

Here height of a point refers only to its two coordinates. The criterion for arbitrarily long finite realizations works more generally whenever I-T is invertible. The growth formula uses irreducibility.

## Finite algorithm

Compute the rational fixed point c=(I-T)^(-1)b and each of its phases under the prescribed steps. None of the phase pairs is the zero vector. From the zero pair one gets a positive output and then two positive entries, which can never return to zero. For length one the first positive output alone suffices.

Take a common denominator D>0 of these phase pairs, for instance the absolute determinant of I-T (the intermediate phases can be obtained by the integral inverses). Form a finite set S of primes as follows.

1. Include the prime divisors of DG.
2. At each phase include every prime dividing both coordinates of the integer column D times the phase pair.

For each p in S put h=1+max over letters g of v_p(g) and M=p^h. On ordered residue pairs modulo M make a partial function. From a terminal pair undo one whole word by the inverse steps. At each newly produced pair (X,Y) for the letter g require

    gcd(X,Y,M) = gcd(g,M).

If a condition fails there is no edge. Otherwise the inverse returns one pair at the beginning of the word. Test whether this partial function has any directed cycle, separately at each prime. If any test fails then k<M^2, since a path of M^2 edges would repeat a vertex. This is necessary because all actual steps can be undone exactly.

At primes outside S the same local cycle exists at c modulo p, with each gcd a unit at p. Thus if all the finite tests pass there is a length k inverse path at every prime. The paths at distinct primes need not have the same period. The test includes complete caps on prime valuations, since h exceeds the maximum prescribed valuation.

## Existence and the height upper bound

For one fixed k, all initial pairs obtained by applying the integer inverse J^k have the form b_k+T^k u for u in Z^2, where b_k=J^k(0). A change to any lattice basis E replaces T^k by E=T^k U for an integral unimodular U. The terminal pair is now Uu. At every prime the initial and intermediate congruences of a chosen inverse path can be imposed simply by setting Uu equal to its terminal residue. In particular this works even at primes dividing G.

For irreducible T the lattice T^k Z^2 has a basis of lengths O_w(G^(k/2)). Indeed Q(v)=det(v,Tv) is integral and vanishes on no nonzero integer vector. Since Q(Tv)=det(T)Q(v) and |det T|=G, every nonzero lattice vector has norm at least a positive constant times G^(k/2). Use the short-vector and basis extension proof in [balanced.md](balanced.md) with index G^k. For the existence-only assertion with reducible T one can just take T^k itself, whose entries are at most exponential in k.

Use the box construction and two prime ranges of [balanced.md](balanced.md) with the following substitutions.

* Take z=C_w k/log k large enough to contain S. The product modulus R uses p^h for p in S and p for every other prime <=z. It has log R=O_w(z).
* Choose the integer parameter class by the independent terminal prescriptions just described. Translate an L by L parameter box, L=k^4, to positive starting pairs by rounding in the basis RE, allowing for the offset b_k. This gives height O_w(R L G^(k/2)) in the balanced case and at most exponential in k in the existence-only case.
* At every one of the lk input phases the linear part in the two box indices is R times the product of the remaining inverse matrices times U. Each of these matrices has determinant +/-g, so reduction is invertible at every p>z. The affine coefficients have O_w(k) bits by the bound on starting height and the fixed finite set of forward maps.
* Thus the excluded proportion for z<p<=L is O_w(k/(z log z)), smaller than 1/2 by choosing C_w sufficiently large. For p>L the same single linear elimination as in balanced.md loses only O_w(k/L+k^2/(L log L)). The surviving pair has exactly the required gcds throughout.

This proves existence at all sufficiently large k, hence also for every smaller k by truncating. It proves the claimed upper bound in the irreducible case.

## Lower bound and the periodic exception

For actual initial and terminal pairs V,W one has D(V-c)=T^k D(W-c). Unless W=c, the form estimate forces ||V-c|| >= c_w G^(k/2) for some c_w>0. If W=c then V=c, so the one-lap orbit from c consists of positive integers and realizes every required gcd, and the pair returns. Conversely this can be checked by rational arithmetic and one direct lap. If this exception holds, for all large k any other initial pair is larger by the lower bound.

## Application to the two mark components

For a nonempty concatenation of either component's return words in [cap.md](cap.md), all homogeneous three-step matrices for 211, 213 and 231 have positive entries. Each multiplies the functional X+2Y by at least 7/6 on nonnegative inputs. Hence the forward lap has a positive eigenvalue >1. This follows directly by applying the inequality to its positive eigenvector, which exists by the quadratic formula for a positive two-by-two matrix. If T had a rational eigenvalue then both eigenvalues would be rational and thus integers since T is integral. The reciprocal of this forward eigenvalue is strictly between zero and one, impossible. The same growth with positive affine additions excludes any positive fixed point. Thus every such word qualifies for the height law or the finite obstruction.

[Exact experiment](local_words.py) and [output](local_words.txt) for the four individual words give the following.

| gcd word | primes checked | result for unbounded finite repetitions |
|---|---|---|
| 213 | 2,3,5 | yes |
| 213211 | 2,3,5 | no, prime 5 |
| 231 | 2,3,5 | no, prime 5 |
| 231 followed by five copies of 211 | 2,3,13,151 | yes |

For the two failures the bound k<25 suffices. The proof that the 20 component cannot continue forever is compatible with arbitrarily long repetitions of its longer word. The seeds are allowed to vary with length.

## Checks independent of the inverse cycle search

[Forward residue computation](word_audit.py) uses rational matrices to compute the fixed point, all phases, prime list and discriminant. For the finite tests it enumerates edges in forward order, allowing every modular solution of gZ=X+Y+g^2 for a pair with the correct valuation at the prime. These are exactly the reversals of the allowed inverse edges. Start with all possible residues, take successive images and stop at stabilization. The final set is nonempty precisely when the finite graph has a cycle. An element of it can serve as a terminal residue for an arbitrarily long inverse path and need not itself lie on a cycle.

The [transcript](word_audit.txt) agrees on all prime tests. In particular, at the longer 20 word the rational fixed point is (-11188/1963,-13610/1963) and the determinant of I-T has magnitude 35334. The four prime powers for the test are 4, 9, 13 and 151. The [constructive check](long_control.py) takes the terminal residues recorded there, forms the initial affine lattice by exact matrix exponentiation and reduction, imposes further primes through a cutoff, and verifies all gcds from the resulting positive seeds. For k=2,10,30,60,120 the [examples](long_control.txt) have k, cutoff, trial and both starting coordinates. The last example has 2160 verified updates. All 120 blocks begin at mark 20. The final pair after the whole string has no imposed actual gcd, which is why the proof in [cap.md](cap.md) uses one extra copy when inferring complete returns.

## Positive periodic control

The exception in the height formula really occurs. Use w=(1,4,3). The inverse lap has T with rows (-6,6) and (5,-3), and b=(-3,-7). Its determinant is -12 and characteristic discriminant 129 is nonsquare. The unique fixed point is (27,32). Directly, the next terms are 60,27,32 with gcds 1,4,3. Every power of the word is realized at this same pair. The form bound applies to starts different from the fixed point, so the minimum height is eventually 32. The test in local_words.py gives the two prime powers 8 and 9 and accepts both. With the opposite orientation, w=(1,3,4) fixes (32,27). This is consistent with the earlier period-three classification.
