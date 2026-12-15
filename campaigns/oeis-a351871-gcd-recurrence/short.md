# Exhaustion of short cycles

Read finiteness.md first. The following is a computational proof strategy with exact Python implementations. No Lean certification of the searches. A length p return includes all cycles of period dividing p.

Rotate to maximum gcd M=g_0. M=1 is impossible since each new term would strictly exceed its predecessor. Write x_0=MX and x_1=MY with positive coprime X,Y. Split at threshold m.

## Matrix boxes

Work in normalized variables x_i/M. At fixed gcd g the new term is the sum divided by g plus g/M. The box routine in boxes.py propagates the two by two affine map bounding one full lap from above. For the first entry if M is unknown but at least m use divisor m and additive 1. For fixed entries g use divisor g and additive g/m. For other unknowns at least t use divisor t and additive 1 since g<=M. The result is

    z <= P z + h,  P=[[a,b],[c,d]]/Q, h=(e,f)/(m Q), z=(X,Y).

When Q>a and det(QI-QP)>0 the inverse of I-P is nonnegative. Hence the floors returned in box bound each component. When every g and M are fixed, these floors are exact if the word is realized. As in finiteness.md the true product must have spectral radius below 1.

For M fixed below m (tight.py), branch on the smallest unassigned gcd in 1..M, breaking ties by index. The most favorable linear contraction uses M at all unassigned entries. If even this fails the spectral test there is no solution. At each proposed minimum use the box for all remaining entries at least that large. A rectangle of area at most 400 is saved for direct enumeration of coprime X,Y, merging by coordinatewise maxima. Larger rectangles are split until all entries are fixed or another bound applies. With all entries fixed, check only the exact predicted X,Y. Returned candidates are always replayed. Enlarged rectangles may also yield true returns at other rotations without maximal initial gcd.

For M>=m (boxes.cover), use zero reciprocal for M and all unassigned entries to test impossibility. The limiting product has rank at most one, so its trace must be below one. Otherwise even the true product cannot contract. Try the smallest unknown value t in increasing order, each time first attempting an upper bound for all remaining values >=t. If it succeeds, retain the whole box. Otherwise assign one of those positions t recursively and then raise t. A None bound would invalidate the run and abort unpacking, so the thresholds are chosen to avoid it. Ties in either routine use increasing index order within equal values. The boxes need only cover, disjointness is unnecessary.

## Checking an unbounded box

For every positive coprime X,Y in the rectangle start at index 1 with pair (YM,M+X+Y), tracking coefficients from finiteness.md. An actual gcd must divide |AV-BU|/Q because this equals |Ay-Bx|. At nonzero determinant branch over its positive divisors consistent with assigned gcds. Requiring gcd(A,gQ) to divide U, and similarly for B,V, follows from gQ dividing each numerator. For determinant zero the unique proportional update suffices.

interval.py also prunes by bounding the remaining trajectory. With M>=r, a coordinate (AM+U)/Q normalized by M lies between A/Q and (Ar+U)/(Qr). Propagate the two endpoint pairs, using zero as a lower bound on unknown outputs and dropping the positive additive part for known lower bounds. The upper bound uses the box rules with m replaced by r. If X,Y lie outside the final intervals discard. All denominators are cleared exactly.

At k=p-2 let x_{p-1}=(BM+V)/Q. The final gcd h divides XM. The last transition forces

    x_{p-1}=(hY-X)M-h^2,    ((hY-X)Q-B)M=V+Qh^2.

With J=X+floor((Br+V)/(Qr)), one has h(Y-h/M)<=J. For Y>1 this gives h<=J/(Y-1). For Y=1 positivity excludes h=M. Now h divides X(M-h), so h<=X(M-h), hence 1-h/M>=1/(X+1), giving h<=J(X+1). Test this finite range or the prescribed h. The right side of the displayed equation is positive so there is at most one M. Replay the actual recurrence.

## Results and reproduction

From the campaign folder with the project Python run tight.py, interval.py and the command below. Thresholds used for lengths 4,5,6,7 respectively are 20,40,100,320. The large run at 1000 for p=7 was superseded by 320. No returns at 4,5,7. At 6 all returns found are rotations of the two period-three cycles. For p=3 see Proof.lean. A fixed point is impossible since F(a,a)=a+2, and a period-two orbit is impossible since F is symmetric and the next two terms would be equal.

    ..\..\.local\venv\Scripts\python.exe -c "from interval import large;from tight import test;large(7,320);test(8,2000);large(8,2000)"

See tight.txt, interval.txt, eight.txt. No conclusion for an incomplete row.

## Unified search

The faster variant unified.py uses partition.py. It starts with all entries unknown except that g_0=M is largest. At a node t is the smallest allowed unassigned value, so M>=t. The limiting trace test in boxes.poss still applies. If box(G,t,t) gives a small enough rectangle, apply interval.search with m=t. This is also allowed for any certified rectangle even if large, so the volume cutoff is purely a speed choice. Otherwise assign the next smallest noninitial gcd with value t, try all tie-compatible locations, then raise t. Every terminating traversal is exhaustive. No output is claimed for a nonterminating traversal.

If only M remains, compose the fixed suffix to obtain

    Q X M = a Y M + b(M+X+Y) + e
    Q Y M = c Y M + d(M+X+Y) + f.

Let C=Q(Q-c), D=Qd+b(Q-c)+ad, N=de-bf. The limiting trace is c/Q, hence C>0. Elimination gives

    Y M(C M-D) = Qd M^2 + Qf M + N.

Here C M-D>0 because det(I-P)=(C M-D)/(M Q^2) for the true linear part. Also QM>b because the first equation has positive other terms. Thus M divides N. If N=0, CM-D divides Q(Cf+dD), a positive integer. Loop over the respective positive divisors, solve for Y and then X, and replay. Floor candidates in the zero case include every exact quotient and may generate redundant tests.

Run ..\..\.local\venv\Scripts\python.exe unified.py from this folder. unified.txt stores the completed lines. This checks the same intervals with a different partition and the exact elimination above. Results through p=8 agree with p<=7 previously and exclude period eight.

## Completed period nine and optimization details

The split search for 8 completed both sides with empty output in eight.txt. The strongest unrestricted run uses fast.py, crt.py, partition.py and the helper files boxes.py and classify.py. Execute ..\..\.local\venv\Scripts\python.exe fast.py from the campaign. In fast.txt the last line for p=9 is 558884 boxes and the candidates (32,60), (60,32), (189,420). The first two are the two shorter cycles in maximal-gcd rotation. Iterating (189,420) gives the repeating word

    189 420 50 57 108 58 85 144 230

with all entries distinct. This gives one least-period-nine cycle up to rotation. Its existence is already indicated by the empirical list at https://oeis.org/A351871 . Uniqueness is the additional computational claim. No novelty assertion.

Details beyond the unified algorithm:

1. Require a gcd 1 somewhere by the proved recurrence theorem Return.returns. At t>1 a box without a fixed entry 1 can therefore be discarded.
2. In the one-free-variable formula divide C,D,N by Q, checking divisibility explicitly. Then Y=(d M^2+f M+N)/(M(C M-D)) using the reduced names. Use M dividing N or, at N=0, CM-D dividing Cf+dD. This is exactly reduced.py. The initial larger-coefficient calculation is much more expensive.
3. Given a constant gcd g on the next pair (AM+U,BM+V)/Q, impose both numerator congruences modulo gQ. Represent the admissible M as R+S j. Each successive congruence reduces to an ordinary linear congruence in j by dividing out the gcd. Reject only if inconsistent. Round the current lower bound on M up to a member of the combined progression. Forgetting some constraints at proportional steps is safe.
4. For an unknown divisor t<=g<=w=min(x,y), convexity gives F(x,y)<=t+max(w,(x+y)/t). Indeed the endpoint at w satisfies this if x+y<=tw; otherwise the t endpoint is larger. Intersect this additional upper bound with the earlier 1+(normalized sum)/t after dividing by M. In the program q=Qr with r the current lower bound on M, so t/r has numerator t^2(q/r) over qt. Endpoints are all integer-scaled. The remaining lower bound for unknown outputs is zero.
5. A second backward step is used at k=p-3. Write h=g_(p-1), j=g_(p-2), H=hY-X, and x_(p-2)=(BM+V)/Q. Then x_(p-1)=HM-h^2. Bound h as before using x_(p-1)/M <= 1+((A+B)r+U+V)/(Qr u) with u the known current gcd or its lower bound t. Necessarily H>0. Because j divides both x_(p-1) and x_(p-2), j divides HV+Bh^2, which is positive. For X>1 also j(X-1)<=x_(p-2)/M+H by the step output XM and j<=M. Enumerate either this range or the positive divisors, or use the fixed j. The second reverse equation gives

       ((jX-H)Q-B) M = V+(j^2-h^2)Q.

   A nondegenerate solution is tested by replay. An identity triggers fallback to the original forward branching, so a degenerate case is never discarded.
6. The odd-only search odd_fast.py uses odd_partition.py to increment possible minima by two, and loops over odd X,Y. Since M is odd and all entries of an odd orbit are odd this is exhaustive. Its forward test is a relaxation allowing even intermediate gcds. At t=1 or higher every box with a certified upper bound can be used regardless of area. The later area heuristic is for termination speed only.

See odd_fast.txt for completed odd-only lines. A progress line with the count and runtime alone is not completion. The alternative mask.py first assigns all positions S of gcd 1, then starts the remaining odd denominators at t=3. For nonunit odd g and distinct inputs, (x+y)/g>=4, so F<=3+(x+y)/3. Equal odd inputs force two subsequent coprime steps. At a position preceding two such steps take the looser F<=3+(x+y)/2, which also holds for equal inputs. The affine majorant sparse.py bounds each rotation when contracting. Only masks whose coordinates are all bounded by 1024 are eliminated this way, after replaying all odd ordered pairs through that size. This excludes no larger actual cycle.

## Mixed parity pruning

mixed.py and mixed_partition.py include only masks with at least one even gcd and cyclic distances 1 or 3 between consecutive even gcds. Indeed on a mixed-parity orbit no pair is odd-odd. From even-even, the next term either is even or gives a single isolated odd term, followed by two even terms. With g odd a mixed input gives even output, showing also that an even gcd occurs. Another filter rejects known distances 2 or 4 between consecutive multiples of three by the argument in density.md.

For neighboring gcds h=gcd(x,y) and g=gcd(y,z) put q=gcd(h,g). If a prime divides q, the recurrence z=h+x/h+y/h implies it divides x/h+y/h. The two quotients are coprime so neither is divisible by that prime. Thus its exponent in y is exactly its exponent in h, so its exponent in g cannot exceed this. Equivalently gcd(g/q,q)=1. The code applies this only where both entries are known. mixed.txt confirms the unrestricted p=9 list and excludes p=10 in this parity class. The odd-only check separately excludes 10, so there is no positive cycle of least period 10.

## Linear restrictions and period 11

strip_run.py and strips_odd.py, run separately with the project interpreter, apply strip.py to discard points from certified boxes. The upper matrix inequalities are those above. For lower bounds carry the homogeneous linear map for fixed steps, assign the first output its lower bound 1, and other unknown outputs their lower bound 0. Intersect the resulting four linear inequalities with the rectangle using exact floor and ceiling division.

With just two unassigned gcds M and g_i one can compute x_(i+1) both forward from (YM,M+X+Y) and backward from (XM,YM). Their respective expressions are

    (a YM+b(M+X+Y)+c)/Q,     d XM+e YM+f.

The backward recurrence is x_j=g_j x_(j+2)-x_(j+1)-g_j^2. Thus D M=N for affine functions D=QdX+(Qe-a)Y-b and N=b(X+Y)+c-Qf. Include both closed regions where D and N-tD have matching weak signs. If D is nonzero replay the unique possible quotient. When D=0 keep the full previous algorithm. This includes i=1 and i=p-1.

For odd cycles, congruent.py also prunes fixed blocks between consecutive known gcds divisible by a prime l in {3,5,7,11}. Immediately after the first such step the first coordinate is zero mod l. Enumerate all second residues. Through the intervening steps (only when all are known units mod l) the output is determined modulo l, and both inputs cannot vanish together. The final pair must vanish modulo l. The backward scan stops at any unknown. All these restrictions are necessary only.

The two strip searches through p=11 ended with no returns at 11 (487336 mixed boxes, 1645398 odd boxes). Both reproduced the p=9 list in the mixed case and no odd returns at 9,10, or mixed at 10. This extends the classification through 11.

## Exact divisor audit

certificates.py replaces divisor routines in fast, reduced and crt as well as ray_long with a common checked generator. It asks SymPy for a factorization, verifies the product and recursively verifies each prime p. The base is 2. The recursion factors p-1, then finds a unit modulo p with power p-1 equal to 1 and power (p-1)/q different from 1 for every prime q dividing p-1. Thus its order is p-1, forcing p prime since a composite p has fewer than p-1 units. A missing proof aborts the run. Enumerate all products of prime powers within these multiplicity bounds. The audit columns count cache misses, largest divisor input and cache misses at or above 2^64. The certified mixed run includes six such large inputs at p=12.

    ..\..\.local\venv\Scripts\python.exe -c "from certificates import cycles;cycles(0);cycles(1)"

See certificate0.txt and certificate1.txt. The former verifies the mixed returns at length 12, 8555979 boxes yielding (32,60), (60,32) and (660,655). The last starts a cycle with word

    660 655 268 924 302 615 918 514 718 618 670 646

with distinct entries, proving least period 12. The first two are period-three cycles. The latter audit handles odd lengths through 11, meaning odd inputs at every period from 4 through 11.

## Period 12 for two odd seeds

No such return exists. The first computation strips_odd.py finished at 48,792,088 boxes with no survivors. The repeat with recursively certified factors used segment.py. Its output counts by number of unit steps from 1 through 11 were

    0 0 0 27871 71650 34418213 12957557 1273695 42908 194 0

The four disjoint parts of the sixth count were 9360474, 6885800, 12961421 and 5210518. Each completed with no surviving pair (a survivor raises an exception). All counts agree with differences of the cumulative counts in strips_odd.txt. This repeats the same mathematical partition with checked divisors, so a shared partition error would remain possible. See oddlower.txt, oddupper.txt and segment0.txt through segment3.txt.

    $py = '..\..\.local\venv\Scripts\python.exe'
    & $py -c "from segment import segment;[segment(12,i,0,1) for i in list(range(1,6))+list(range(11,6,-1))]"
    foreach ($i in 0..3) { & $py segment.py 12 6 $i 4 0 }
