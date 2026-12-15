# Uniform coprime frequency on odd trajectories

## Theorem (computer-assisted)

Let x,y be arbitrary positive odd seeds. Write C(n) for the number of coprime states among the first n ordered pairs, starting with (x,y). With r=771/1000,

    liminf C(n)/n >= (1 + log(2)/(520 log(1/r)))/3 > 67/200.

The right side of the first inequality is about 0.3350418364. There is no divergence hypothesis. Every hypothetical odd cycle of length p must therefore contain strictly more than 67p/200 coprime states. The theorem does not exclude all such cycles.

### Multiplicative block estimate

For a block of n transitions starting in state (x,y) and ending in state (u,v), let

    W = r^(3c-n) max(u,v)/max(x,y),

where c counts the coprime input pairs of those transitions. W multiplies on concatenation. Thus multiply both coordinates by r^2 at each coprime step and by 1/r otherwise, after applying the recurrence to the actual terms. We claim every state starts a block of length from 1 through 520 with W<=1/2.

Use H=10000. The two exact finite assertions, proved by enumeration as described below, are:

1. As long as every input sum x+y of a block is at least H, all block lengths 1 through 400 have W<=4. At length 400, W<=1/2.
2. For every positive odd pair with x+y<H some length 1 through 121 gives W<=1/8.

If the first 400 input sums are all high, take 400 steps. Otherwise use the prefix up to the first low state, at most 399 steps, and then its low-state block. This gives the claim, since 399+121=520. Parity persists because x/g and y/g are both odd.

Repeat the construction. At the end of k blocks with total length n, positivity of the final maximum implies

    r^(3C(n)-n) <= max(x,y) 2^(-k) <= max(x,y) 2^(-n/520).

Take logarithms, recalling log r<0. The gap between consecutive endpoints is bounded by 520, proving the liminf bound also between endpoints. The final strict comparison can be checked using 32*771^13 > 1000^13.

## Low-state calculation

low.py loops over all 12497500 ordered odd pairs below the sum threshold. It updates the true integers by Euclid gcd and checks 8 r^(3c-n) max(u,v) <= max(x,y) by integer powers. The maximum first success is 121 and the sum of all first success lengths is 353980129. The run aborts if any check is missing. Low-state blocks are allowed to cross above H.

low_audit.py instead loops by even sum and maintains a lower bound for max(x,y) r^(n-3c), in units 2^-64. It rounds down at each multiplication or division, and uses a split quotient x/g+y/g in the recurrence. Acceptance is sufficient because the computed lower bound already dominates eight times the current maximum.

## High-state calculation

The implementation high.py 10000 keeps the actual input residues (a,b) modulo 3, a count of forced coprime steps still to come, and a closed interval for the share t=y/(x+y). The list of rational endpoints is explicit in the program, comprising hundredths and a few additional subdivisions. There is no discretization of input values. Bounds cover whole intervals.

Keep a collection of upper rectangles (U,V) for the coordinates multiplied by the accumulated weight r^(3c-n) and divided by the original maximum. Start from (1,1) in every band and residue with no forced steps. The following transitions are exhaustive for a high input. Put S=x+y and z=g+S/g.

* For g=1,3,5 use h=g. Then 1/h <= z/S <= 1/h+h/H.
* For g>=7 and S/g>=6, take h=6. Then 0 <= z/S <= 1/h+h/H, because (g-h)(S-hg)>=0.
* Otherwise the odd reduced pair (j,k)=(x/g,y/g) is (1,1), (3,1) or (1,3). In such a branch (x,y)=(jT,kT), z=T+j+k. The actual input share must be k/(j+k). The output share z/(y+z) is between 1/(k+1) and (H+(j+k)^2)/(H(k+1)+(j+k)^2). For the scaled coordinates, the corresponding T is at most min(U/j,V/k), and z at most this bound times 1+(j+k)^2/H. The case j=k=1 forces the next two gcds to be one since (T,T+2) and (T+2,2T+3) are coprime for odd T. The case (3,1) forces at least one because (T,T+4) is coprime. The high threshold ensures these exceptional steps have g>1.

For the first two cases with band [l,u], the output share is bounded above by (H+h^2)/(H+h^2+h H l) and below by 1/(1+h u) in the exact g=h cases or zero otherwise. The new unweighted coordinates are bounded by V and (U+V)(1/h+h/H). Scale both by the step weight. In all cases pass to **every** closed band intersecting the allowed output share interval.

If both residues vanish, 3 divides g. Then allow all three output residues, and allow h=3 or h=6, apart from the exceptional transitions above. Otherwise g is a unit modulo 3 and the output residue is g(1+a+b), hence use sign + for g=1, sign - for 5, and either sign for h=6. In the exceptional branches enumerate T modulo 3 consistent with the two inputs, and use T+j+k modulo 3. A forced step can only have g=1.

Clip an upper rectangle (U,V) in a new share band [l,u] using U<=V(1-l)/l when l>0 and V<=Uu/(1-u) when u<1, interpreted as upper bounds on the actual corresponding coordinates. Keep both original bounds as well by taking minima. All these bounding maps are coordinatewise nondecreasing. Hence within the same band, residue and forced-step state one can discard rectangles dominated coordinatewise by another. This proves coverage by induction even if a path through the abstract states is not actually realizable.

The program uses exact rational band endpoints and rounds coordinates upward to multiples of 10^-22. It checks the bound at every prefix. At length 400 the maximum scaled numerator is 4638234957908241424633, below 5*10^21. The second implementation high_audit.py uses the complementary fraction x/(x+y), separate integer interval logic, ceiling arithmetic with denominator 2^64 and a different domination pass.

## Reproduction

From this campaign directory run the project interpreter ..\..\.local\venv\Scripts\python.exe on low.py, low_audit.py, high.py 10000 and high_audit.py. See the correspondingly named text outputs. No random choices or floating-point mathematical decisions are involved. This proof has no Lean verification. Earlier limiting versions in density.md motivated the argument but are not prerequisites.

### Independent audit results

low_audit.py again obtained maximum 121. Its sum 353980134 is five above the exact total. The conservative integer rounding delayed acceptance by four steps at (2313,135) and one at (5397,3843), as reproduced in low_ties.py. Since every delay is nonnegative, this accounts for the full discrepancy. high_audit.py found the largest prefix numerator 39525027149676330015 and final numerator 8556033322226632584, with denominator 18446744073709551616, confirming both required inequalities. These independent numerical checks use the same mathematical branch analysis.

## Stronger time-independent certificate, December 13

For odd positive seeds we obtain the stronger bound

    liminf C(n)/n >= log(1301/1000) / log(1301/597) > 27/80.

The coefficient is about 0.3377957282. The strict comparison follows by 597^27 * 1301^53 > 1000^80. This version does not use the earlier 400-step horizon.

Use the same high and low threshold and the same high transition proof as above, multiplying both coordinates by a=597/1000 at coprime steps and b=1301/1000 at noncoprime steps. Thus W now denotes a^c b^(n-c) times the ratio of terminal to initial maxima.

For high steps a fixed list of upper rectangles is closed under all possible moves. The list is envelope.json. The key [i,x,y,h] gives the band index for the second-coordinate share, the two input residues modulo 3, and forced coprime steps remaining. Each allowed upper rectangle is represented by a pair of integer numerators with common denominator 10^22. The initial state (1,1) is covered at every band and residue with h=0. Every entry has both coordinates <=4. The transition from each entry is covered in every possible successor state. Therefore every high prefix of arbitrary length has W<=4.

To verify the certificate use envelope_check.py. It has no dependency on the search program. It indexes the complementary share x/(x+y) in reversed order, computes intersections with exact rational endpoints and uses exact fractional bounds, clipping the second coordinate after using the first. This is valid since the improved bound on the first is already valid. It checks 1152 states, 2307 rectangles and 199614 transition inclusions. To regenerate the data run envelope.py 10000, which imports high_weight.py and uses upward rounding and a queue of undominated bounds. The exploratory finite-horizon trials high_weight.txt and sharp.txt are unnecessary.

For all 12497500 low odd pairs, low_weight.py certifies W<=1/8 at some length <=150. The sum of first success lengths is 374391057. At every low state use that block. Concatenate any preceding high prefix and the low block to get W<=1/2. If only a high prefix is left it costs at most 4. If an incomplete low block remains after a high prefix, each of its steps has weight-adjusted maximum ratio <=4 since F(x,y)<=x+y+1<=3 max(x,y), and 3b<4. Hence for **all n**

    a^C(n) b^(n-C(n)) <= 4^151 max(x,y),

using positivity of the final pair. Taking logs gives the displayed bound and an explicit finite-time allowance. In particular a hypothetical odd cycle of length p must contain strictly more than 27p/80 coprime states.
The independent implementation low_weight_audit.py agreed on all aggregate checks (12,497,500 pairs, maximum 150, total 374,391,057).
