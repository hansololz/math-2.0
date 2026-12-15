# A finite graph obstruction to two types of linear escape

## Result

For mixed trajectories (at least one even seed), the following two escape schemes are impossible when all primitive slopes are at most 600.

* A nonperiodic trajectory having an eventually periodic gcd sequence, with primitive velocities as in neutral.md.
* A progression of proportional returns as in rays.md, when it admits arbitrarily long affine windows with the slope bound. There is no fixed-word assumption.

The bound on slopes is independent of period, intercepts and scale. This is an exact computer-assisted result, not Lean verified. The separate final section treats short proportional returns even without a slope bound.

## Parity and determinant

Use the reductions of neutral.md and rays.md. In a primitive affine segment let the two velocity coefficients be x,y and the actual values X,Y. Write L=xY-yX. This is an integer independent of the translation parameter. In the periodic-gcd case we can take that parameter to be kD and the adjacent primitive velocities to be w_i,w_(i+1). In the proportional case use the primitive slopes in rays.md. Adjacent slopes are positive coprime integers. The two allowed kinds of edge are

    constant g:    z=(x+y)/g,    L'=gy-L/g,
    reset:         L=0, z=1,    L'=y(x+y).

In the periodic-gcd escape case L cannot vanish because then the actual pair would be proportional to the primitive pair and its gcd would grow. Conversely in the proportional case L=0 is a reset, necessarily at even-even with odd slopes by rays.md, away from the ends. At all constant steps g divides L and x+y.

In either case the actual parity of every interior term is opposite to its slope parity. To see this, at an even-even pair both slopes are odd, either by the reset theorem or because g is even and divides the sum of coprime slopes. If the next term is odd then the following two gcds are odd, giving the next even-even pair after three steps. Let the initial slopes be x,y, the next z, then c,e. We have c=(y+z)/h and e=(z+c)/k for odd h,k. Since c and y are odd, z is even. These alternatives exhaust the interval between any two successive even-even pairs. In long proportional windows we ignore a fixed number of steps at each end, so all invocations of the interior assertions in rays.md are justified.

It follows that L has parity x+y and g has parity x+y at constant steps. Each transition (x,y,L) -> (y,z,L') must again have L' of parity y+z. A reset needs both x,y odd. These are necessary conditions; the graph can admit spurious paths.

## Uniform determinant range

Let H bound the slopes. There cannot be more than two consecutive steps with g=1, by actual parity. At a constant step g>=2, g<=2H, and |L'|<=2H^2+|L|/2. A reset produces |L'|<=2H^2. At g=1 the increase is at most H. Thus on a cyclic word the maximum K of |L| satisfies K<=2H^2+K/2+2H, giving K<=4H(H+1). For a proportional window beginning with a reset the same bound holds by induction on groups starting with a reset or g>=2 and followed by at most two ones. Windows can be made arbitrarily long by taking sufficiently many consecutive progression blocks, with a buffer at both ends.

## Exhaustion

For each ordered coprime x,y in [1,H], begin with every integer L in [-4H(H+1),4H(H+1)] of parity x+y. Each iteration takes all forward images in the allowed slope range. No clipping of the determinants is necessary. Store a union of closed step-two intervals for each pair. For an input interval [a,b] and g dividing x+y with the required parity, put q=gy. The output determinant lies in

    q-floor(b/g) <= L' <= q+floor(-a/g).

Keep the parity y+z. The preimage is g(q-L'), of the correct parity: for even g this is immediate, and for odd g we have z odd. Remove q only when it actually belongs to the output interval of that parity, since this corresponds to L=0, handled separately by the reset formula. A reset image is a singleton. Merge overlapping intervals of the same parity and neighbors at distance two. Coprimality persists because z divides x+y, or z=1.

Running compact.py gives empty after 87 iterations at H=100 and 171 at H=600 (compact.txt). Thus no infinite path within these restrictions exists. Earlier slopes.py instead used the looser initial radius 12H^2, and reached empty after 88 steps at H=100 and 118 at H=240 (slopes.txt, slopes240.txt). Both use the same interval recurrence. The first draft's parity splitting bug was corrected before these runs.

For a separate small check slope_graph.py uses depth-first cycle detection between even-even pairs. It bounds the determinant at those pairs by 8H^2 since in at most three steps the older determinant is halved and the additive part is at most 4H^2 in absolute value (alternating signs and each term at most 2H^2). The search starts only at even-even pairs immediately before a new odd term. Such vertices have 4 dividing x+y and v2(L)<v2(x+y), since g even, z even and L' odd. A cycle containing no such term would have only even-even steps, so every slope update is at most the average. Cyclic maximality then forces all slopes 1. At (1,1) a reset gives L'=2, then g=2 would give odd L''=1, impossible. With no reset, L'=2-L/2 cannot have an integral periodic solution. The DFS found no cycle at H=19,35,55,95. See slope_graph.txt and slope_larger.txt.

## Short proportional returns, no height restriction

Use ray_long.py and ray_cover.py. As in rays.md, suppose a block of length P returns from aT,bT to a(T+d),b(T+d) within the progression. Work at an interior block. Its initial step resets. Make each step homogeneous on slopes by assigning the fictitious denominator x+y at any reset, so that z=(x+y)/g still holds. This denominator is even. The cyclic mask of even denominators has successive gaps 1 or 3, and steps 0,1 are even. The all-even mask was excluded above.

Start the slopes at b,1 after step 0. Process steps 1 through P-1. The last slope is b. Given denominators h_i the computed last slope is (c b+d_0)/Q with d_0>0 and Q>0. Thus c<Q. The coefficients c/Q and d_0/Q are nondecreasing in the reciprocals of the h_i by positivity. Test a partial assignment by setting free reciprocals to zero. If the resulting coefficient of b is at least 1, discard it. Otherwise let t be the minimum remaining denominator and put each free denominator at its least permitted value >=t with the correct parity. If the resulting c<Q, the floor of d_0/(Q-c) bounds b. Propagate floors from this upper bound using the same denominators to bound every slope. If the maximum is <=H one may use the interval result, if the bound for b is zero discard, and if t exceeds twice the maximum reject because a free denominator must divide the sum of its inputs. Otherwise assign the next minimum t at every eligible position, with increasing positions for ties, then increase t. These loops terminate since at large t the limiting coefficient is strictly below 1, giving bounded slopes.

With one remaining denominator h, closure reads

    (A+C h)b=B+D h.

Here A+C h=Q-c and B+D h=d_0, both affine by using the denominator-cleared matrix product. C>0 by the limiting test. The code checks K=CB-AD>0. For any solution A+C h is a positive divisor of K, by eliminating h. Loop over these divisors, impose integrality and positivity, and replay the full slope recurrence, requiring adjacent coprimality and the stated parity mask. The last-free-variable routine may retest ties. Finally use raycheck.check to propagate intercepts, detect actual resets, test divisibility, and require proportionality again at the end. This procedure can accept spurious histories but rejection is conclusive.

longcorrect.txt has no candidates at P=4..13 with H=0, using no interval cutoff. At P=13 the largest slope in the tested words was 15176364285. For P<=3 an even-even reset would require another even-even pair on the next step, so either the whole word is even-even or P>=4 by the allowed gaps. There is no assumption that the words in successive blocks coincide.

Reproduce from this directory with ..\..\.local\venv\Scripts\python.exe followed by compact.py, or the same interpreter followed by

    -c "from ray_long import solve;[solve(i,0) for i in range(4,14)]"
    -c "from slope_graph import solve;[solve(i) for i in (19,35,55,95)]"

The exact tracker statement was rechecked on December 13 at https://lefttosolve.com/p/oeis-a351871.R1.H2.R3.H2 . Neither restriction excludes unbounded slopes in a hypothetical larger-period example.

### Extensions and checks

longplus.txt excludes P=14,15 as well using H=600. Run the project interpreter on the command below from this directory.

    -c "from ray_long import solve;solve(14);solve(15)"

The test at 15 visited 11363604 nodes, tested 101997 slope words including possible duplicates from ties, with 93182 above the cutoff. The maximum slope in this traversal was 552263058555893. No large candidate remained. A factorization audit using ray_fast.py and certificates.py produced the same counts through these two lengths. For the latter rerun

    -c "from ray_fast import *;solve(14);print(stats);solve(15);print(stats)"

In detail write the full numerator matrix of steps 1 through P-1 as [[u,v],[c,d_0]] over Q. Closure requires b=d_0/(Q-c), and the other output must be a=(u b+v)/Q=(v+(-1)^(P-1))/(Q-c), since the determinant of the numerator matrix is (-1)^(P-1) Q. Thus if v+(-1)^(P-1)=R+S h, the divisor A+C h in the preceding proof also divides CR-AS. Intersect the two divisor lists by taking a gcd. Certificates.py verifies prime factors via recursive full multiplicative orders as detailed in short.md. See certificates.txt through 14 and ray_fast.txt at 14 and 15.

A tempting descent on reset-to-reset edges is false. ray_exact.py with slope bound 751 and length bound 35 found 65 edges between odd primitive rays with compatible even scales. These include (155,91) -> (287,473) with scale increase 6, disproving descent both of the product and of the sum. For its scale and arithmetic progression see the rise entry of ray_exact.txt. The program solves the required congruences first and then, for each prime of L/g, excludes remaining progressions which would make the gcd too large. The final witness is checked directly against every gcd condition. The earlier oddlarge.txt already disproved product descent alone.
