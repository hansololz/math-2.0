# A quantitative return theorem

For all positive seeds with maximum M, set k=max(8,ceil(log2 M)). A coprime adjacent pair occurs within

    13 + 8 (k-8)(k+5)

transitions, counting the initial pair at time zero. In particular every orbit has infinitely many such visits. The estimate uses a small finite check. A second proof below avoids reliance on a large search.

## Proof by contraction

For M<=256, coprime.py directly tests all 65536 pairs. The maximum first visit time is 13, attained at (123,198) and (171,150). The code stops with an error if a visit is missing in the tested range.

Now M>256. In a run of gcd 2 let delta=y-x. The new difference is 2-delta/2, so 3 delta-4 is multiplied by -1/2. This is a nonzero integer initially, of absolute value at most 3M+4 < 2^(k+2). There can therefore be at most k+1 such steps. Each increases the maximum by at most 2. Set N=M+2(k+1).

The next gcd is 1 or at least 3. Equal inputs u,u give u+2. For odd u the next pair is coprime, and for even u the following output is u+3, also yielding a coprime pair. For distinct inputs and gcd g>=3 we have g<=N/2 and the output is at most g+2N/g. By convexity this is at most the larger endpoint value on [3,N/2], namely 3+2N/3. Take one further step. If the new pair is equal use the same equality argument. Otherwise either there is a coprime pair, or the next gcd is again at least 3 (same bound), or it is 2 and the output is at most

    2+(N+3+2N/3)/2 <= 5N/6+4.

Thus within k+5 transitions we find a coprime pair or reduce the maximum to at most 11M/12. Indeed 20(k+1)+48 <= 2^(k-1) < M for k>=9, by induction from 248<=256. Repeat, recomputing k at each block. It never increases at block boundaries. Eight blocks at most halve the maximum since (11/12)^8 < 1/2. Reaching 256 takes at most 8(k-8) blocks unless a coprime pair occurs earlier. This proves the bound. Apply it starting one transition after each visit for the infinite conclusion.

## Separate local maximum argument

Suppose an infinite tail has no coprime pairs. It cannot have equal neighbors, by the equality argument above. For distinct inputs with larger entry H and gcd g>=3, H>=2g and the next term is at most g+2H/g-1<=H, using (g-2)H>=g(g-1). For g=2 a strict increase requires difference 2 and gives H+1. Therefore a strict record M>=18 at least four places into the tail must have preceding inputs M-1,M-3 in that order, since the reverse order gives consecutive integers after the step.

Let A precede M-1, and h=gcd(A,M-1). Then

    A=h(M-3-h)-(M-1).

The case h=M-1 is impossible from the formula. For 3<=h<=(M-1)/2 the right hand side exceeds M by concavity and the endpoint inequalities (at 3 it is 2M-17, at the other endpoint (M-1)(M-9)/4). Thus h=2 and A=M-9. But the term M-1 generated using A and an earlier term at most M cannot exceed the maximum of g+(M+A)/g over 2<=g<=A. Its endpoint values are M-5/2 and M-8+M/(M-9), both less than M-1. This contradiction bounds the entire tail, forcing a cycle.

On such a cycle take a maximum M. Neither of the two preceding terms can equal M. Equality with the immediately preceding term was excluded, and equality two places back gives consecutive equal terms by symmetry. Thus the same argument applies with earlier terms bounded by M. It remains only to exclude cycles with M<=17, which already follows from the first 17 by 17 cases of coprime.py.

This reduces all trajectories to successive returns to the coprime locus. Bounding the next visit time does not bound the sizes at an unbounded succession of visits.

## Removing the finite check from the qualitative theorem

In fact there is no record of the indicated form for any M. Use the same notation and assume M is at least the four preceding terms. Equality with either input is impossible as above. The pair (M-3,M) cannot be coprime, so 3 divides M-3. Also M-1 is even. Thus M is 9 or at least 15. Since h divides M-1, h cannot be 3. At M=9 the only possible proper divisors h>=2 are 2 and 4 and both give A=0. For M>=15 and h>=4 use the endpoint values 3M-27 and (M-1)(M-9)/4, both exceeding M. Hence h=2. The same final contradiction works for M>=15, since M/(M-9)<=5/2. This proves the local obstruction without a grid.

Among all four-term blocks after a supposed last coprime pair, take one of least maximum K. Each of the next four terms is strictly below K by the obstruction, contradicting minimality. This argument establishes the unquantified result without computational premises.

## Amortized strengthening

On *every* positive orbit there are at least order sqrt(n) coprime visits in the first n transitions, with an explicit allowance for the initial size. This is stronger than applying the bit-length-squared bound separately to each interval between visits.

Use H=x+2y. For gcd 2 the new height is exactly H+4. For distinct inputs and g>=3, x+y>=3g implies z<=3+(x+y)/3, so

    H' = y+2z <= 5H/6 + 6.

Equal inputs give H'=H+4. A coprime step always gives H'<=2H+2. Thus any noncoprime step adds at most 4: in the distinct g>=3 case this follows directly from z<=2+(x+y)/2, since (g-2)(x+y-2g)>=0.

Partition the infinite trajectory into blocks as follows.

* At H<=1024, stop the block just after the first coprime step. It takes at most 254 transitions by the quantitative theorem. Its ending height is at most 2(H+4*253)+2, hence at most 4096 H.
* At H>1024 take the maximal initial run of gcd 2 of length j, where j<=log2(3H+4) by the difference identity. If the next step is coprime or has equal inputs, continue through the first coprime step. This takes at most j+3 transitions, and multiplies H by at most 4096.
* Otherwise take just one additional step, with distinct inputs and gcd>=3. The resulting height is at most 5(H+4j)/6+6 <= 11H/12. To see the last inequality, for 2^s <= H < 2^(s+1) with s>=10 one has j<=s+2 and 40(s+2)+72<=2^s by induction.

Every block either accounts for a coprime visit or decreases H by a fixed factor. Write C for the visits in the first n transitions and L=log2(H_initial)+12C. At completed block boundaries heights are bounded by 2^L, and there are at most L/log2(12/11) completed decreasing blocks since H stays at least 1. Allowing a last incomplete block gives

    n <= (1+C+L/log2(12/11)) (L+260).

Indeed j+3<=L+6 at any large starting boundary, including the last incomplete one. This proves the stated asymptotic for each orbit. For an odd orbit there are no gcd 2 steps, so replace L+260 by 254 to obtain a positive linear lower bound even without an escape hypothesis.
Prior work warning. The [H1 tracker](https://lefttosolve.com/p/oeis-a351871.R1.H1) already marks a quantitative odd-seed coprime return result proved in the Hiphex reduction. The all-positive extension, estimates and formalization here should be compared separately. This does not establish the no-repeat step H2.
