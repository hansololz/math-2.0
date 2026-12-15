# A frequency obstruction for odd escape

Let g_i be the gcd of the ith pair (zero based) and C(n) count g_i=1 for 0<=i<n. On every **non-eventually-periodic** trajectory from two positive odd integers,

    liminf C(n)/n >= (1 + log(1/2)/(1203 log(7685/10000)))/3 > 1/3.

This is a necessary condition, not a proof that an odd cycle cannot exist. The argument has an exact finite computation in half.py (Python, no external packages). It does not certify this statement in Lean.

## The limiting branches

Parity persists since both inputs, their gcd and both quotients are odd. A nonperiodic trajectory tends to infinity. Otherwise infinitely many output terms z are bounded, whereas the preceding inputs have sum g(z-g)<=z^2/4 and hence some ordered state repeats.

Write r=7685/10000. For a block of length m with c coprime steps give its terminal pair the scalar weight r^(3c-m). Equivalently multiply by r^2 at coprime steps and by 1/r otherwise. Use the maximum norm. Consider any sequence of blocks of the same finite length whose initial norms tend to infinity. Divide the whole trajectory in each block by its initial norm. By subsequence extraction assume each branch below is fixed at each position and normalized coordinates converge (they stay bounded since F(x,y)<=x+y+1). Vanishing pairs remain zero thereafter in this limit. The following bounds on the unweighted limit update (x,y) -> (y,z) apply before multiplying by the step weight.

* If g=1 then z=x+y. If g=3 then z=(x+y)/3.
* For other g and distinct odd reduced inputs with sum at least 6, z<=(x+y)/5, improved to (x+y)/6 when 3 divides g. Indeed before normalization, for h=5 or 6 with g>=h and (x+y)/g>=h one has g+(x+y)/g <= h+(x+y)/h by expanding the product of two nonnegative differences.
* The only remaining reduced pairs are (1,1), (3,1), (1,3). For actual inputs (T,T) the next pair is (T,T+2), followed by two coprime steps since gcd(T,T+2)=gcd(T+2,2T+3)=1 for T odd. For (3T,T) the next pair is (T,T+4), followed by at least one coprime step. Both updates in the limit have equal coordinates. The third case (T,3T) gives (3T,T+4), with limit ratio 3 to 1. These rules may overlap earlier ones harmlessly.

## Exclusion modulo three

Mark a step if 3 divides g. There cannot be exactly one or exactly three unmarked steps between consecutive marks. Immediately after a mark the pair modulo 3 is (0,a). Each unmarked step sends (x,y) to (y, +/- (1+x+y)). If a=0 there is an immediate mark. If a=2 the next two unmarked steps reach (0,0), and if a=1 they reach either (1,0) or (2,+/-1), neither of which can yield (0,0) in one further unmarked step. After just one unmarked step the first entry is nonzero in both cases.

## Reproducing the bound

Run ..\..\.local\venv\Scripts\python.exe half.py from this folder. It found a maximum weighted coordinate of at most 499434145911167479/10^18 after 1203 steps. Only integer operations enter the bounds. The elapsed seconds column has no mathematical role.

For clarity, the dynamic program stores upper rectangles (u,v) in units 10^-18, grouped by mark history and a closed band of t=x/(x+y). Start at (1,1) as upper bounds for every band. History 0..4 counts unmarked steps since a mark capped at 4, starting unrestricted at 4. Negative states force one or two upcoming coprime steps. On leaving the forced steps the history is forgotten, enlarging the set of paths. All intersections with bands include endpoints.

If z=(x+y)/h the output fraction is h(1-t)/(1+h(1-t)), decreasing in t. For an upper bound on z only, the possible output fraction extends to 1. The code rounds interval endpoints outward in units 1/10000. Tags 1,3,5,6 refer to the corresponding denominator bounds. Tag 7 maps to (3T,T) with T<=min(u,v/3); tags 8,9 map to (T,T) with T bounded respectively by min(u/3,v) and min(u,v). Tag 7 allows either mark status subject to the exclusion, while tags 8 and 9 forget the history after their forced steps.

The code multiplies each image by the indicated weight, rounds coordinates upward and clips each rectangle to a new band [l,h] by the necessary bounds x<=yh/(1-h) and y<=x(1-l)/l whenever the denominators are positive. Discard only coordinatewise dominated bounds in the same band and history. All updates are monotone in the upper bounds for a fixed tag and band. This proves coverage inductively, including limits at band endpoints.

## From a block to density

The strict margin below 1/2 implies that every sufficiently large actual starting pair has weighted output norm at most half its initial norm after 1203 steps. Otherwise the subsequence argument above gives a forbidden limit. For a nonperiodic orbit this applies to all disjoint blocks sufficiently far out. Multiplying their inequalities and using that terminal norms are at least one gives

    (3C(n)-n) log r <= (n/1203) log(1/2) + O(1)

at block boundaries. The bounded remainder does not change the liminf. Divide by the negative log r to obtain the claim.

## Stronger independent residue calculation

residue.py gives a second bound by tracking the actual residues (a,b) mod 3 and the fraction y/(x+y), instead of gap histories and x/(x+y). It uses r=771/1000 and scale 10^22. At 750 steps its upper numerator is 958959780958424664134, strictly below one tenth of the scale. Thus the same proof gives the stronger inequality

    liminf C(n)/n >= (1 + log(1/10)/(750 log(771/1000)))/3.

For an unmarked step the last output residue is g(1+a+b) modulo 3. For g=1 and 5 use the exact signs, for larger unmarked g allow either sign with denominator 6 as the upper bound whenever the reduced sum is at least 6. At a mark allow all output residues and use denominator 3 exactly or denominator 6 as an upper bound. For an exceptional reduced pair (x,y) in {(1,1),(1,3),(3,1)}, enumerate T mod 3 compatible with both residues and take output residue T+x+y. The scaled output is proportional to (y,1), while the actual next two or one gcds are forced as in the first calculation. The reciprocal fraction update is 1/(1+h t) with t=y/(x+y); for an upper bound on the output the lower end is replaced by zero. Transitions use exact Fraction comparisons, and floor plus one bounds each coordinate from above. The two calculations use separate transition code and different state information. Both rely on the limiting argument.
