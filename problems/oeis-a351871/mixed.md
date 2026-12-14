# Large gcds forced by parity

All statements here refer to positive seeds with at least one even entry, called mixed for brevity (both even is included).

## A theorem for every mixed seed

There are infinitely many adjacent pairs with gcd at least 3. This statement is verified by Mixed.frequent in Proof.lean. The remaining quantitative estimates and the cap-three analysis are informal.

A mixed pair stays mixed. In fact for one odd and one even entry the gcd is odd and the new term even. Call an even-even pair (X,Y) a mark. The next mark is either one or three steps later. Suppose from some point on all gcds are at most 2. At a mark we then have g=2 and the next term Z=(X+Y)/2+2. Classify marks by (X,Y) modulo four, with ranks as follows.

| Residues | Rank | Next mark |
|---|---|---|
| 2,0 | 0 | three steps later, rank 0 |
| 2,2 | 1 | one step later, rank 0 or 1 |
| 0,2 | 2 | three steps later, rank at most 2 |

The case (0,0) would violate the cap. For rank 1 the next term is even, hence the new mark is (Y,Z). Otherwise the next term is odd and the two following gcds must be one. The next mark is (W,U)=(Y+Z+1,Y+2Z+2), so U=Y mod 4. In particular the rank cannot increase.

At consecutive rank-one marks |3(Y-X)-4| halves, by direct substitution. This is a nonzero integer. At repeated rank zero or repeated rank two use

    x=X+3,   y=Y+3,   q(x,y)=2x^2+3xy-3y^2.

At the next mark the shifted pair is ((x+3y)/2,x+2y) and q becomes -q/2. It cannot vanish, since reduction mod 3 would force 3 dividing x, then 3 dividing y after dividing the equation by 3. Divide both by 3 and repeat. Thus the absolute value is a positive integer which halves on each equal-rank transition. Choose a mark of minimum rank on the tail and among those one minimizing the corresponding absolute value. The next mark contradicts minimality. This proves the theorem.

## A logarithmic gap estimate

At a pair put H=max(X,Y)+3. During any step the new H is at most 2H since F(X,Y)<=X+Y+1, by (g-1)(X+Y-g)>=0. At a mark both candidate absolute weights are <=8H^2. Thus a constant-rank run beginning with height H takes at most 3(4+2 log_2 H) steps through the next change of rank, or through the first subsequent mark violating the cap. Indeed at most floor(log_2(8H^2)) transitions can retain the rank, and we allow one additional transition. Here an intervening violation can only shorten the wait. From a general initial pair there are at most two steps to a mark or violation, then at most three rank runs. With h=log_2(max(X,Y)+3) initially and t elapsed steps, a run starting at time t therefore ends by

    t' <= 7t + 12 + 6h.

Iterating from t=2 three times gives 1370+342h. Hence some gcd at least 3 occurs within this many steps. Applying the estimate anew after each success, and using at most one extra bit of height per step, gives at least a positive constant times log n such occurrences among the first n steps for any fixed seed and sufficiently large n.

## If all gcds are eventually at most three

The same ranks apply. The even gcd must still be two. When Z is odd let h,k in {1,3} denote the two subsequent odd gcds. Then

    W=h+(Y+Z)/h,    U=k+(Z+W)/k.

For an odd divisor h, h^2=1 mod 4, and multiplying an even residue by any odd number preserves it mod 4. Hence W=1+Y+Z and U=1+Z+W=Y mod 4, as in the unit case. The rank is eventually constant and cannot stabilize at rank one by the same halving argument. Thus eventually every block has three steps with labels 2,h,k.

Write ab for (X mod 3,Y mod 3). The full list of possible three-step transitions is below. A semicolon in the data separates different labels.

    01 -> 02              (h,k)=(1,1)
    02 -> 01 or 02               (1,3)
    10 -> 21                     (1,1)
    11 -> 20                     (1,1)
    12 -> 22                     (1,1)
    20 -> 01 or 02               (3,3)
    20 -> 12 or 20               (3,1)
    21 -> 11                     (1,1)
    22 -> 10                     (1,1)

Indeed Z=2-X-Y mod 3, a gcd 3 is required exactly at two zero residues, and after division by 3 all three residues may conservatively be allowed. Delete the simultaneous zero mark since 6 is forbidden. In particular a (3,3) block occurs at most once within a consecutive string of three-step blocks.

In one of the two communicating classes the only block types are 211 and 213. In the other they are 211 and 231. The homogeneous matrices for 213 and 231 respectively are

    [ 1/2  3/2 ]       [ 1/6  1/2 ]
    [ 1/3  2/3 ]       [ 2/3   1  ].

Each has positive eigenvalue lambda=(7+sqrt(73))/12>1, with a positive eigenvector. In either class 211 dominates its companion entrywise, and all affine additions are nonnegative. Compare the initial positive vector with a small positive multiple of the eigenvector. It follows that on any mixed trajectory with an eventual cap of three both coordinates grow at least as fast as a positive constant times lambda^(n/3) (use the positive intermediate updates as well).

In particular **every mixed cycle contains a gcd at least four**, sharp since 27,32,60 has gcds 1,4,3. A mixed trajectory with an eventual cap of three would be an exponential counterexample to A351871. Existence is unresolved. Its gcd sequence could not even be eventually periodic by Drift.alternative.

## Explicit rarity of the exponential alternative

There is a sharper counting bound here than the general power saving. Let s_* be the unique positive solution of 6^(-s)+12^(-s)=1, approximately 0.327153. For each fixed s>s_*, the number of mixed seeds with coordinates <=N whose first 3 ceil(log_2 N)+5 gcds are all <=3 is O_s(N^(1+s)). In particular one can use s=1/3 since 6^(-1/3)+12^(-1/3)<1.

For a word of gcd labels write G for their product. Among finite words of **whole mark blocks** satisfying the above restrictions, the sum of G^(-s) is finite for s>s_*. To see this, the rank can drop at most twice. Thus there are at most two stretches of triple blocks and at most one stretch of single 2 steps, with the rank changes included in the stretch of their source. Single steps give a geometric series. In the component {01,02}, first returns to 02 have products 6 and 12. In the other component, first returns to 20 have products 6 and 6 times 2^5=192. In both cases sums over concatenations converge by the geometric series, and initial and terminal incomplete returns have bounded length. The sole possible change of component inside each triple stretch costs one additional block. Initial steps to the first mark contribute at most two further labels from a finite set. These bounds also hold if the cap is known only up to the final block, provided the ending mark still satisfies the cap.

Stop immediately after the first whole mark block bringing G to at least N (including any initial steps). For N>9 this occurs within the stated time since each whole block contributes a factor at least two. The ending mark is within the tested range. Then G<18N or G=18N at worst, and by the convergent weighted sum there are O_s(N^s) possible stopped words.

For any one word, composing the inverse integer affine maps (y,z) -> (g(z-g)-y,y) shows that the initial pair belongs to a translate of an integer lattice of index G. Such a translate has O(N) points in the seed box when G>=N. Indeed its first-coordinate projection has positive spacing d, and the vertical spacing is G/d by a triangular basis. The count is at most (1+N/d)(1+Nd/G)<=1+3N. Summing proves the estimate. The count is from time zero, with no unbounded transient allowed.


### Lean refinement

Mixed.geometric in Proof.lean gives a separate fully checked route to exponential growth with a slightly smaller factor than the matrix argument. Assuming the actual positive recurrence, a mixed start and every gcd from some N at most 3, there is an i>=N such that for every j>=0, writing X=a(i+3j), Y=a(i+3j+1), W=a(i+3j+3) and U=a(i+3j+4), one has

    7(X+2Y) < 6(W+2U).

Choose a minimum rank on the tail. At rank one the halving descent still applies. Among marks of minimum rank prefer a first coordinate divisible by 3 if possible. That property persists because in that case Y is not divisible by 3, h=1 and W is divisible by 3. The preferred marks therefore cannot take a 233 step. All three remaining blocks give the strict inequality directly, which iterates. Mixed.periodic_large formally deduces arbitrarily late gcds >=4 in a positive periodic mixed trajectory. These and Mixed.frequent passed the launcher with only the three standard axioms in lean-report.txt. The higher matrix factor, logarithmic gap and rarity estimates remain informal.
