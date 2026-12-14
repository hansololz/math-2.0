# Constraints on long backward branches at a peak

Continuation of [scale.md](scale.md), 14 December 2026 UTC. Proof candidate under review. These arguments do not assume an upper bound on the period.

## 1. Setting and quantifiers

Fix a positive integer H. Consider a positive integer trajectory of the recurrence F in [problem.md](problem.md) lying on a cycle. On a finite segment assign every term a positive integer slope at most H. For two consecutive slopes A,B and actual terms X,Y let g=gcd(X,Y). We allow the following transitions to the next slope C.

* **Ordinary** means A+B=gC.
* **Proportional** means AY=BX and C=gcd(A,B).

The actual next term is F(X,Y) in either case. These are exactly the two kinds of positive-slope transition used in the large-scale analysis, but here we need only the displayed relations. The cases can overlap.

The bounded-slope conclusion below has two parts.

1. In any such segment the number of consecutive transitions with bounded primitive determinant and constant slope gcd is uniformly bounded in terms of H and the determinant bound alone. In the odd case the segment length is at most a constant depending on H plus O_H(log M), where M is the cycle maximum.
2. Fix an odd reduced peak fraction u/m from [scale.md](scale.md). If there were cycles with this fraction and arbitrarily large M, there would be an infinite backward branch at this fraction, each finite prefix realized for arbitrarily large scales on cycles. On every such branch, after finitely many steps the slope gcd is constant, there are no proportional steps and the primitive determinant grows in absolute value at least exponentially with distance toward the past. **The ordinary gcd labels cannot be ultimately periodic in that direction.**

The same proof of aperiodicity applies to any compatible infinite branch as above with fixed affine constants and slopes. It makes no assertion about an abstract slope path that fails to lift to arbitrarily long segments on actual cycles.

## 2. Deterministic propagation at bounded determinant

The gcd of each adjacent slope pair divides the gcd of the preceding pair. Indeed gcd(B,C) divides gC-B=A in the ordinary case, and the two gcds coincide in the proportional case. Thus on a run where that gcd is constant, divide all slopes by it, obtaining coprime adjacent slopes x,y. Write

    L = xY-yX.

In the ordinary case z=(x+y)/g is the next normalized slope, so

    L' = y F(X,Y)-zY = gy-L/g.

In the proportional case (X,Y)=(xS,yS), g=S, z=1 and L'=y(x+y). In particular if L=0, the proportional formula always gives the actual next term. An ordinary step with L=0 and z different from 1 is possible in the abstract hypotheses when S is small. We address this ambiguity explicitly.

Fix K>=1, R=lcm(1,...,K). For |L|<=K use the record

    (x,y,L, X mod R,Y mod R).

There are at most J=H^2(2K+1)R^2 possible records. Two pairs sharing a record differ by an integer multiple of R(x,y), by coprimality and the equality of L. If L is nonzero, the actual gcd divides |L| and is determined by the record (it equals gcd(X,Y,R)). A difference kR(x,y) therefore becomes kR(y,z), since g divides x+y. If L is zero and the rule is proportional, the difference becomes kR(y,1). This is why one can propagate congruences despite division.

In particular, on a segment with only ordinary steps at L nonzero and proportional steps at L zero, equal records at two indices i<j are impossible if all records from i through j are within the bound. From i to j the two values would change by kR times their normalized slopes. To see the sign, take the smaller of the ratios of each actual term to its slope at i. Every new ratio is strictly greater than this minimum. In the ordinary step it is a weighted average of the last two ratios plus g/z. In the proportional case it is their common value plus x+y. The minimum cannot decrease, so k>=0. If k=0, the final newly generated coordinate has ratio strictly greater than the initial minimum. For length at least two both final coordinates do, which rules out k=0. For length one a repeated slope pair requires x=y=1, and equality of the actual pairs requires X=Y=F(X,Y), impossible since F(X,X)=X+2. Thus k>0. All further repetitions of the block now follow by the difference formulas, which guarantee the same gcd at every nonzero determinant and use the exact proportional formula at every zero. This gives unbounded terms, impossible on a cycle.

At any ambiguous zero with ordinary z different from 1, S<=x+y<=2H. The actual pair then lies in [1,2H^2]^2. An actual periodic trajectory through this finite square has bounded height depending only on H, since each pair has a unique future. A quantitative length bound for arbitrary slope assignments with such steps would need to exclude repetitions with this extra choice. We therefore use the following direct observation instead. If a record with L=0 is followed by a non-proportional slope choice, then z=(x+y)/S>=2. Along the segment the minimum actual-to-slope ratio increases strictly every two steps, as above, regardless of ambiguity. At such a zero the minimum is S<=2H, a positive integer. At most two such exceptional choices occur for each S. Breaking at these at most 4H steps proves a uniform bound (4H+1)(J+1)+4H on consecutive bounded records.

## 3. Odd trajectories and the determinant estimate

In a constant slope gcd run, every ordinary g is odd and <=2H. Consecutive ordinary gcd-one steps form a run of length at most H, since each newly produced slope is strictly larger than the preceding one. In every H+1 successive transitions there is a proportional step or an ordinary g>=3. At every step the additive term in the determinant formula is at most 2H^2 in absolute value. Consequently across any block of length b=H+1,

    |L_end| <= |L_start|/3 + 2b H^2.

Set K0=3b H^2. At successive block boundaries, the excess above K0, truncated at zero, decreases by at least a factor three. The initial determinant has absolute value at most HM. After at most 1+ceil(log_3(HM)) whole blocks it is <=K0, using integrality. All later records have |L|<=K0+2b H^2, allowing for incomplete blocks. Section 2 bounds the remaining length. There are at most 1+floor(log_2 H) constant-gcd runs, since every strict drop loses at least a factor two. This proves part 1 with an effective, very large additive constant.

## 4. Passage to the infinite backward branch

Write (Y,M)=(ut,mt) with t growing. The preceding pair is ((m-u)t-1,ut) by the peak argument in scale.md. That note shows that at every fixed node and above a fixed threshold there is a finite set of possible backward steps with integer slopes bounded by m and fixed affine constants. A zero slope permits only bounded scales at that node. Retain a child realized at arbitrarily large scales and induct. Each retained node has its own fixed affine expressions in t. It is never necessary to realize all nodes on the same cycle. The only common data needed in the following argument are the slope and determinant at each phase and the fixed ordinary labels.

Along this infinite branch, the slope gcd eventually stabilizes toward the past. After normalization the determinant L is an integer independent of t, because the slopes of X and Y are proportional to x and y. Every finite segment is realized on a cycle. Section 2 therefore bounds consecutive bounded records uniformly, even though the realizing scale can change. For any K>=K0, a block boundary with |L|<=K propagates this bound forward to every subsequent block boundary and the bound K+2b H^2 in between. Thus such a boundary cannot be arbitrarily far in the past. The same reasoning starting at any position gives |L|>K throughout the sufficiently distant past. In reverse, each block then satisfies

    |L_start|-K0 >= 3 (|L_end|-K0).

This gives the claimed exponential lower bound, applying the inequality to each offset modulo b. All sufficiently remote steps have nonzero L, hence are ordinary.

## 5. A prime obstruction to periodic backward labels

Suppose the ordinary labels are ultimately periodic backward. The bounded integer slope pair evolves deterministically backward given the label, via (y,z) -> (gz-y,y). Adjoin the phase in the label period. The finite state repeats eventually. Discarding another finite prefix, take a joint period l of the slopes and labels. Its gcd product G exceeds one, since consecutive ones would strictly increase the forward slopes.

At a fixed phase let v=(x,y) be the normalized slope column and let T(V)=A V+c be the inverse affine map for one whole lap on actual pairs V. This is the composition of the integer affine maps

    (Y,Z) -> (g Z-g^2-Y,Y).

Thus A v=v and det A=a=(-1)^l G. Write D(V)=det(v,V). The determinant one lap earlier is

    D(T(V))=a D(V)+d,      d=det(v,c).

One may choose the phase so d is nonzero. Here is the detail raised in the [local critique](loop-review.txt). At phase i write the one-step forward scalar map as f_i(s)=g_i y_i-s/g_i. It is invertible over the rationals. For the forward lap let U_i=f_(i+l-1) composed with ... composed with f_i. Periodicity gives U_(i+1) f_i=f_i U_i. Taking inverse laps gives U_(i+1)^(-1) f_i=f_i U_i^(-1). Each inverse lap acts by s -> a s+d_i and therefore has a unique fixed point s_i=d_i/(1-a). Substitution in the conjugacy identity gives s_(i+1)=f_i(s_i). If all d_i vanished then s_i=s_(i+1)=0, contradicting f_i(0)=g_i y_i>0. This selects one phase, without claiming nonvanishing at every phase. Let D_n denote the determinants n laps backward there. They are unbounded in absolute value by Section 4.

### Infinitely many prime factors

The nonzero values of D_n have infinitely many prime divisors between them. Otherwise take the finite set of all such primes. For primes dividing a, the identity

    (a-1)D_n = a^n ((a-1)D_0+d) - d

makes their valuations eventually constant since d is nonzero. Fix a sufficiently late n0 with D_n0 nonzero. For every remaining prime p of the set, the recurrence is a permutation modulo p^(1+v_p(D_n0)). At all indices n0 plus multiples of a common return time the valuations thus stay fixed. This would bound |D_n| on an infinite subsequence, contradicting its growth.

### Forcing a forbidden gcd

The eigenvalues 1 and a of A are distinct. Let P=(A-aI)/(1-a) be projection onto the line of v. The rational vector Pc is nonzero. To see this, write the forward lap as V -> B V+e where B=A^(-1), Bv=v and e is nonnegative with at least one positive entry. A positive left eigenvector w of B for eigenvalue one exists directly: conjugate by the diagonal matrix with diagonal v to make a row-stochastic two-by-two matrix with positive off-diagonal entries. Its left fixed vector can be taken as the two off-diagonal entries in reverse order, then undo the conjugation. The off-diagonals are positive for every nonempty product of the positive-label forward matrices. Hence wc=-wAe=-we<0 and wPc=wc.

Choose a prime p dividing some D_n, excluding all prime divisors of a(a-1) and the finitely many primes at which Pc vanishes or has undefined reduction. The order r of a modulo p divides p-1. Over the field of p elements A^r=I and

    T^r(V)=V+r Pc,

since the transverse geometric sum vanishes. This is a nonzero translation parallel to v. At the phase with p dividing D_n the actual pair lies on that same line modulo p, since v is primitive. Among it and the next p-1 samples taken r laps apart toward the past, one pair must therefore be zero modulo p. This is impossible because its prescribed gcd is a factor of G, coprime to p. All these samples belong to a single finite segment, which by hypothesis is realized on a cycle. The argument is uniform in its scale t.

This proves part 2. In particular an eventual loop of backward labels cannot explain an unbounded family of peaks at a fixed fraction. A nonperiodic backward tail is still possible under the argument. The hypothesis of arbitrarily long compatibility is essential. A finite path does not become impossible merely because its slopes repeat once.

## Adversarial checks

The [symbolic checks](identity_audit.py) verified both determinant formulas, propagation along a slope line, the weighted ratio identity, the conjugacy formula for the stationary determinants, and the affine-power identity in a basis beginning with v. In that basis the matrix has rows (1,h) and (0,a). For j nonnegative the power acts by

    (P + a^j(I-P)) V + j Pc + ((a^j-1)/(a-1)) (I-P)c.

One can extend v to an integral basis of determinant one because its coordinates are coprime, so reduction at good primes causes no additional denominators.

The [algebraic example](identity_audit.txt) of slopes (1,1,2) and labels (1,3,3) has a=-9 and the three inverse shifts d are 10, 0 and 60. Thus it would be wrong to assume every phase has a nonzero shift. The conjugacy argument only needs one. This is a test of the affine maps, without claiming the actual recurrence realizes that loop. The symbolic checks confirm local equalities, without certifying the infinite-branch argument.
