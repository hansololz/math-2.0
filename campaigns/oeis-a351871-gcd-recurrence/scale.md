# Odd peaks with a small reduced denominator

Computer-assisted argument, December 13, 2026. No Lean claim for the searches. Let M be a maximum term of a hypothetical odd cycle, and y the term immediately before it. Write

    y=u t,    M=m t,     t=gcd(y,M),     gcd(u,m)=1.

The conclusion below constrains the reduced denominator m regardless of the cycle length. In particular, the size of t itself is not assumed bounded. For the independent height search see peaks.md.

## Starting the backward calculation

The predecessor y is strictly smaller than M because equal terms produce a larger term. Both t and gcd(M,z) must exceed 1 where z=t+u+m follows M. Otherwise the next unit update would exceed M. Thus m is odd and m>=3.

The term preceding y must be (m-u)t-1. To see this, the update producing M cannot use equal inputs since then M=y+2 would be coprime to odd y. If the inputs were distinct with gcd h>=3, their larger value L would be at least 3h and the smaller at most L-2h. The output would be at most h+2L/h-2<L, impossible. Thus the update uses gcd one.

Start with this preceding pair. Maintain possible scales as a progression t=r+D j for integers j>=0, and the current pair as

    x=A t+a,   y=B t+b,     0<=A,B<=m

with integral coefficients. The use of y now denotes the second coordinate at the current node. Initially A=m-u, a=-1, B=u, b=0. The initial rule is gcd(x,y)=1. Scaling starts with all odd t such that M exceeds the independently excluded height.

## Enumerating predecessors

Given a valid predecessor w with h=gcd(w,x), write

    w=h(y-h)-x,    h divides x,     gcd(x/h,y-h)=1.

At each node set T=|a|+4m(|b|+4m)+1. Record every current t below T for separate checking. Raise T first in the following terminal cases. If A=0 and x=a>0, the term w before x is <=a^2/4, since producing a requires an input sum h'(a-h') for some h'. Therefore y<=w+a+1<=floor(a^2/4)+a+1. This gives the extra threshold floor((floor(a^2/4)+a+1-b)/B)+1. The looser a^2+|b|+a+2 in scale_bound.py also works. If B=0 and y=b, then x<=b^2/4, covered by the threshold b^2+|a|+1. At least one slope is positive since only a nonterminal node can generate the next node.

For t>=T and positive A,B we have y>=t/2. Put k=y-h. If h,k both exceed 4m, then (h-4m)(k-4m)>0, hence hk>4m(y-4m)>=4m(t-|b|-4m)>2mt by T. This contradicts hk=w+x<=2mt, so the smaller factor is <=4m. Also at least one of h and j=x/h is <=4m when h>y/2, since x/h<=4m then.

* If h<=y/2, enumerate constant odd h<=4m. The new term has slope H=h B-A and intercept c=h(b-h)-a with |c|<T. Thus H must lie in [0,m], equivalently it suffices to try positive h up to floor((m+A)/B), discarding negative H. For H=0 require c>0 and for H=m require c<=0. Solve h dividing x as a linear congruence along the progression. Retain the rule that x/h and y-h be coprime. If some fixed integer greater than one divides both expressions throughout the progression, reject. This test uses only the gcd of the four integers comprising their values at the first scale and increments along the progression. In scale_filter.py it is repeated for earlier rules at every refinement.
* If h>y/2, then both j=x/h and k=y-h are <=4m. Since x=j(y-k), we have (A-jB)t=j(b-k)-a. The right hand side has absolute value <T, so A=jB and a=j(b-k). Thus j=A/B, k=b-a/j are forced integers. Here j is odd and k even, k>j by positivity, and gcd(j,k)=1. Use w=(k-j)(B t+a/j). Its intercept is bounded in absolute value by 4m(|b|+4m)<T. The new slope must again be at most m.

The branches may overlap, which does not affect coverage. The other optional pruning uses gcd(mt,t+m+u)=gcd(m(m+u),t+m+u). This has period dividing m(m+u). Reject only if every possible residue gives one.

## Finite remainder

Each recorded window consists of m,u,r,D,n and stands for t=r+D j with 0<=j<n. One need not check all the preceding congruences. Starting at the peak pair (mt,t+m+u) it suffices to show that some later term exceeds mt. This rejects even a superset of the remaining possibilities.

forward_scale.py carries two terms A j+a, B j+b and peak M j+c over a finite parameter interval. If the second term exceeds the peak at both endpoints, it does so throughout. Otherwise, let h=gcd(A,B) and L=|Ab-Ba|/h. When L>0 the gcd of the terms divides L by linear combination. Thus the gcd is periodic in j with period L/gcd(L,h), since both coordinates have increments divisible by L over this period. Split on residues if the period is sufficiently small. The updates are exact integer affine maps after splitting. If L=0 the terms are in the fixed coprime ratio A/h to B/h, and the gcd is h j+a/(A/h). The next term follows immediately. Any unsplit rows go to a generated scratch file todo.txt. TailWindows.cs checks each remaining parameter explicitly until a term exceeds its own peak, aborting on an unresolved case. Arithmetic is checked unsigned 64-bit with the peak bounded by 10^18.

## Bounds and reproduction

scale_bound.py 27 (see scale_bound.txt) uses the backward argument without processing finite windows. All 77 choices of m,u completed in 741846 nodes with maximum depth 90. Every exceptional peak was less than 10^77. Hence a hypothetical odd cycle of maximum >=10^77 must have m>=29. The larger exploratory scale49.txt includes interrupted branches and is not used for a uniform conclusion.

For the sharper unrestricted-height run take the independently verified cutoff 1000000. The following commands run from the campaign folder. The first script writes windows2.txt, the second produces a large disposable intermediate file, and the last checks the remaining windows. No time-limited output counts as a proof unless every case finishes.

    $py='..\..\.local\venv\Scripts\python.exe'
    & $py scale_bound.py 27
    & $py scale_filter.py 11
    & $py forward_scale.py
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\tailwindows.ps1

The cap on the number of branches and the depth limit in the first two programs must never trigger for a claimed case. Earlier versions back_peak.py, allscale.py, allscale2.py and scale_windows.py were exploratory. The first used only limiting slopes, the next two stopped at large finite windows, and the fourth used fewer congruence checks.


## Completed results

**Every odd cycle would have m>=13**, so the gcd of its maximum M and the preceding term would be at most M/13. There is no assumed period or height bound. The cutoff used in scale_filter.py was 1000000, independently covered by OddPeaks.cs. The backward run for m through 11 had no unresolved node. There were 4699 window positions for m=7, 5628917224 for m=9 and 8158356993 for m=11, counting overlaps. No positions remained for 3 or 5. Of the total 13787278916, affine comparisons resolved 9084395824. The remaining 4702883092 positions on 3346748 rows were resolved by TailWindows.cs, with a complete line in tailwindows.txt. The independent arithmetic samples in audit_windows.py verify the input file hashes, 2744 full direct trajectories at selected window positions and sampled residual endpoints. The script also checks the counts of all residual rows and inputs. These samples are not an independent exhaustive traversal.

**For M>=10^87 one must have m>=45.** The additional run scale_tight.py 51 (tight_scale.txt) finished all 199 coprime pairs with m<=43, at most depth 96 and 1534532 nodes in total. Every recorded exception was below 10^87. Here all earlier coprimality rules are retained, and the initial hit test simply removes factors of the stride repeatedly from m(m+u). If none remain and the first scale gives a coprime pair then every scale does. The script starts beyond the verified cutoff 1000000. At m=45 and beyond some limits intervened, so no general conclusion there.

The regenerable 289 MB scratch file todo.txt is deliberately excluded from Git and is hashed along with windows2.txt in windows.sha256. Run the three finite-window commands above in order and then audit_windows.py. Use the Windows project interpreter. The SHA-256 check includes the Windows newline convention.

## Second implementation and final checks

rebuild_windows.py verified both saved SHA-256 hashes and reconstructed the 155 starting windows with multiplicities. It tests congruences by listing roots over a complete period of indices, checks necessary coprimality on the first two scales and enumerates the small factors directly. The second stage uses two-point interpolation on each split, compares the generated records in order with every row in todo.txt, and checks the counts. The validity of interpolation uses the determinant and proportional cases proved here. The two programs share those mathematical criteria.

ReplayResidual.cs independently traversed all 3346748 rows in descending parameter order within each row. It evaluates the input at each index by multiplication, uses signed checked arithmetic, sums the two separately divided coordinates, and aborts on more than 5000 updates without passing the peak. The terminal verified line in replayresidual.txt records 4702883092 positions and 20168653182 updates. This and rebuild_windows.txt complement the earlier sample checks. They are independent implementations of the arithmetic, not separate mathematical proofs of branch coverage. To repeat after regenerating the scratch data, with assertions enabled

    ..\..\.local\venv\Scripts\python.exe rebuild_windows.py
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\replayresidual.ps1

## Final threshold audit and stronger corollaries

The second backward implementation also checked the entire completed portion of tight_scale.txt. Run audit_tight.py and then proof_checks.py in this folder with the project interpreter. For each of the 199 coprime pairs (m,u) through m=43, the total number of exceptional positions and the maximum exceptional height matched. See audit_tight.txt and proof_checks.txt. These checks used every branch for the large-height argument, without directly simulating all finite exceptions beyond m=11.

Group the records by the largest denominator considered. If the maximum exceptional height for all m<=d is strictly less than 10^e, a putative odd cycle of height at least 10^e must have m>=d+2 by oddness. The tighter pruning supersedes the earlier 10^77 threshold for d=27. For instance the largest recorded height through d=27 is 204795708326563021189546610643243416923, strictly below 10^39.

| Minimum M | Necessary minimum m |
|---:|---:|
| Any | 13 |
| 10^17 | 15 |
| 10^24 | 19 |
| 10^26 | 21 |
| 10^32 | 23 |
| 10^39 | 29 |
| 10^54 | 33 |
| 10^61 | 35 |
| 10^65 | 37 |
| 10^70 | 39 |
| 10^73 | 41 |
| 10^75 | 43 |
| 10^87 | 45 |

In particular the bound at height 10^77 from the final table is now 43. The maximum recorded exceptional height is an upper bound from a superset of possibilities. None of these exceptions has been shown to lie on an actual cycle.

## Verification of the restart point at m=13

The [restart test](restart_check.py) compared the count and maximum exceptional peak from both backward implementations for each of the six possible numerators. The same independent low-height cutoff of 1000000 applies. For u=3,5 there are no windows. For u=7,9 direct iteration from (ut,13t) overshot 13t in every one of 662 and 1145603 positions respectively, with an abort after 500 updates if any case was unresolved. See [output](restart_check.txt). These direct checks have only one implementation.

Therefore an odd cycle with reduced denominator exactly 13 requires u=1 or 11. The corresponding 109 and 105 windows have 13323037026 and 142078575253 positions respectively, with overlaps. These are pending, not verified overshoots. To continue use reconstruct(13,u) in rebuild_windows.py for each of these two numerators, preserving the existing m<=11 data. Do not interpret the absence of a printed window from scale_filter.py at m=13 as exclusion. Its output guard is m<=11.


## All heights at denominator 13, 14 December 2026 UTC

The pending cases from the preceding section are now **excluded**. Combining this with the previous m<=11 computation gives M/gcd(y,M)>=15 in any odd cycle, for every maximum M and immediately preceding term y. This is computer-assisted, without a period bound, and has no Lean certification.

The large formerly untested windows are overwhelmingly due to nodes with one zero slope. For example the first u=1 row when sorted by size has 13138658333 positions and x=198021803. The first u=11 row has 141736194611 and x=62681237. Instead of assuming the previous coprimality tests are exact, test **every** position, including overlaps and extraneous positions. Use the backward argument and independent height cutoff 1000000 above. The old [restart check](restart_check.txt) supplies the zero counts for 3 and 5 and the small forward checks for 7 and 9.

| u | Rows | Positions | Post-peak updates summed | Maximum updates |
|---:|---:|---:|---:|---:|
| 1 | 109 | 13323037026 | 29551402065 | 332 |
| 3 | 0 | 0 | 0 | n/a |
| 5 | 0 | 0 | 0 | n/a |
| 7 | 6 | 662 | 1370 | 37 |
| 9 | 6 | 1145603 | 2495579 | 149 |
| 11 | 105 | 142078575253 | 945893415474 | 340 |

Here an update count starts from (mt,t+m+u) and stops at the first new term above mt. Each position is a scale in a specific window and may duplicate a scale from another window. All totals in the two largest rows matched in two different integer algorithms.

* [First implementation](gpu_peak.py) uses [reconstruct](rebuild_windows.py), ascending progressions and a binary gcd on odd values. On subtraction strip all powers of two, which preserves the odd gcd. Counts, sum and maximum are combined by warp. [Pilot](gpu_pilot.txt) compared the GPU counts with Python arbitrary-precision arithmetic on partial and full warps, and 100003 positions at each end of each dominant row. See [u=1](gpu_13_1.txt) and [u=11](gpu_13_11.txt).
* [Second implementation](gpu_euclid.py) regenerates windows with linear congruence inverses, checks equality including multiplicity with the first method, traverses in descending order from (ut,mt), applies Euclid remainders and sums the two quotients separately. A shared-memory block reduction checks the coverage, step sum and maximum. It discounts the initial update from the counts. See [u=1](euclid_13_1.txt), [u=7](euclid_13_7.txt), [u=9](euclid_13_9.txt) and [u=11](euclid_13_11.txt).
* The algorithms share the backward mathematics, the same GPU and [local CUDA bindings](cuda_local.py). Inputs have positive odd t, positive even strides and mt<2^61 in the first implementation, mt<2^62 in the second. While iterating both inputs are at most mt, and the output is at most 2mt+1 by (g-1)(X+Y-g)>=0. Thus unsigned 64-bit arithmetic suffices. Positions are batched and strides are checked. Upper limits of 1000 and 2048 updates respectively abort on any unresolved position. Neither triggered. Reproduction requires the final complete or verified line with zero skipped positions, as in the logs.

Run from the campaign with the project interpreter, assertions enabled, on the recorded RTX 5080 installation with local NVRTC 13. No package installation is part of the check. Set process affinity before starting. Each command is sequential. The audit reads the original first-run transcripts for its final comparison.

    (Get-Process -Id $PID).ProcessorAffinity=3
    $py='..\..\.local\venv\Scripts\python.exe'
    & $py gpu_peak.py
    & $py gpu_peak.py 13 1 300
    & $py gpu_peak.py 13 11 600
    foreach($u in @(7,9,1,11)){ & $py gpu_euclid.py 13 $u 1500 }

The [overlapping divisor tree](divisor_tree.py) was an alternative to GPU traversal. Small thresholds hit a node cap. It is not used as evidence for any bound. The first open denominator is now 15. At u=1 alone there are more than four quadrillion positions under the old backward cutoff, motivating a structural change.

### Additional CPU audit of the denominator-13 result

[scale13_audit.py](scale13_audit.py) directly starts at every (ut,13t) with t positive odd, 13t<=1000000 and u in {1,3,5,7,9,11}. All 230772 overshoot. This removes the need to import a height-search result in the m=13 case itself. Beyond the cutoff it compares the backward counts and maxima, verifies every transcript row's progress and compares the two GPU step sums grouped by window length to handle ties in traversal order. It also replays both small sets exhaustively and tests endpoints, midpoints and deterministic samples in all nonempty sets. The [audit transcript](scale13_audit.txt) records 155402758544 total window positions and 975447314488 post-peak updates. In contrast, the m<=11 results above still use earlier campaign data.

There is a useful modular redundancy in the largest u=1 window. The source branch requires simultaneous coprimality of the following pairs, among others, in its inverse steps.

    (5t+358,7t-361),  (t+403768,8t-370330),  (10t+13641,11t-6159).

For t congruent to 1, 2 and 0 modulo three, respectively, one of these pairs has both entries divisible by three. The GPU test still covered this window in its entirety. This observation is specific to a branch of the inverse calculation, not an exclusion of every parameter in all other branches.
