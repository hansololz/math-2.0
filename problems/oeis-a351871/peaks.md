# Searching by maximum term, without a period bound

Computer-assisted results for A351871. The complete lines of the output files, rather than elapsed time or the requested cap, determine the achieved bounds. Integer arithmetic is used throughout.

## A necessary condition

Let M be a maximum of a positive periodic orbit and y its predecessor. Then y<M, since equal inputs give M+2. If z and w are the next two outputs, both must be <=M. This requires gcd(y,M)>1 and gcd(M,z)>1, since a unit update involving M would exceed M.

In fact M must have at least two distinct prime factors. Let g=gcd(y,M), m=M/g>1. Choose a prime p dividing gcd(M,z). If p does not divide g, take a second prime from g. If p divides g, it cannot divide m, since otherwise gp divides M, g^2 and gz and hence also y by gz=g^2+y+M. This contradicts g=gcd(y,M). Take a second prime from m. This local result, requiring only y<M and the two bounded outputs, is Lean-verified as Peak.twoPrimes in Proof.lean. It works for both parity classes.

## Odd maximum search

For odd inputs the gcd and both reduced inputs are odd, so the next term stays odd. Write y=g u, M=g m with g,m odd at least 3 and 1<=u<m odd. The program OddPeaks.cs tries all these triples in the requested height interval (Low,High], then filters on gcd(m,u)=1 and gcd(M,z)>1 with z=g+m+u<=M. The first test ensures the input gcd was g. Starting with (M,z) iterate until an output exceeds M. The program throws an exception after 20000 unresolved transitions and prints a checked line only on exhaustive completion. Every possible maximum in that height interval must have survived such a test, so no odd cycle can have a tested maximum.

Outer-loop indexing is by g and 16 times the thread count residue classes of the odd cofactor m. For each g the first odd m is max(3, (floor(Low/g)+1) bitwise-or 1), and each residue class advances by twice the class count. The upper bound is floor(High/g). There are floor(m/2) possible u. Each line of peaks.txt contains

    checked Low High raw_triples filtered_pairs transitions max_steps witness_y witness_M seconds

Arithmetic cannot wrap. The code checks High<=10000000, all simulated terms up to the terminating iteration are bounded by M, and the first term above M is at most 2M+1. The 64-bit counters dominate the tested ranges by the triple count times the 20000-step limit (even a bound H^2 for the number of triples suffices at H=2000000). The mathematical computations use no floating-point values. Timing and scheduling do not enter any test.

The second program AuditOdd.cs independently enumerates M first, finds each divisor together with its cofactor by trial division, and descends over the odd multiples y of each divisor below M. It recomputes gcd(y,M), and checks the same overshoot directly. It has a different iteration limit of 300 and a time cutoff between chunks. Compare the filtered count, total and maximum of steps for completed rows in auditodd.txt. The direct Python check peaks_check.py additionally compares 0..5000 and 5000..7500 by literal ordered pairs (no divisor parametrization), verifies every raw count and replays each reported witness.

## A finite consequence for odd initial pairs

For a verified upper cutoff H and largest reported max_steps J, every odd pair of positive terms at most H eventually generates a term above H within (ceil(H/2)+1)(J+3) updates. Indeed a strictly decreasing run below the cutoff has at most ceil(H/2) terms, and equality forces a strict increase. Once a pair with increasing coordinates (y,M) is reached, either one of the two preliminary steps already exceeds M, or the tests give a new record within J+1 steps. This can restart at the first such record since its predecessor is smaller. There are at most ceil(H/2) possible successive record heights. This is a finite growth bound, not divergence.

## Mixed cycle classification

For the mixed case, BoundedCycles.cs visits all strict ascents 1<=x<y<=120000 with at least one even entry. The search is a traversal of a finite graph, stopping on leaving the square. At an ascent its two-bit flag is 00 if unseen, 01 on the active path and 11 after the path has finished. Nonascending states need no flags since a strictly decreasing positive run is finite and equal inputs force an increase. Mixed parity persists. Every cycle in the square includes an ascent, so detecting precisely the returns to active flags yields each cycle once. A completed flag can be safely reused since the rest of its path was already processed to exit or a detected cycle. This reasoning does not infer anything about an orbit returning after leaving the square.

When y is odd the initial x loop uses even x only, otherwise it uses all smaller x. The allocated rows have ceil(y/4) bytes, with the two-bit flag at shift 2(x mod 4) in byte floor(x/4). The path stores the pair as two 32-bit halves of a 64-bit integer. The final count is checked against sum_(y=2)^H floor((y-1)/(1+(y mod 2))). All arithmetic is bounded as in the odd case. The run in boundedcycles.txt completed with 5399970000 ascent states and 8588377425 transitions.

Exactly five cycles up to rotation have maximum <=120000. All are mixed. Each is identified by the lexicographically least ordered pair, its period and its maximum.

| Pair | Period | Maximum |
|---|---:|---:|
| (27,32) | 3 | 60 |
| (27,60) | 3 | 60 |
| (50,57) | 9 | 420 |
| (268,924) | 12 | 924 |
| (613,2954) | 29 | 36168 |

The individual cycles were known or observed previously. The bounded completeness test is a separate claim. In particular a cycle with some small states can have a much larger maximum, as in grid.txt.

## Reproduction

Use Windows PowerShell from the campaign folder. These scripts compile the supplied C# source in memory using the already installed Windows .NET compiler. No installations. The mixed search uses about 1.8 GB for the flags. Preserve existing outputs if repeating.

    foreach ($H in 200000,400000,600000,800000,1000000,1200000,1400000,1600000,1800000,2000000) {
        powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\peaks.ps1 ($H-200000) $H 12
    }
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\boundedcycles.ps1 -High 120000
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\auditodd.ps1
    ..\..\.local\venv\Scripts\python.exe peaks_check.py
    ..\..\.local\venv\Scripts\python.exe -c "from peaks_check import verify; verify()"

For a separate all-scale exclusion when M/g is small see scale.md.

## Final height bounds

All ten contiguous intervals in peaks.txt completed through H=2000000. There were 116846640131 raw triples, 29131259094 filtered pairs and 221282043207 post-filter transitions. The longest run used 255 transitions, witnessed by (407309,1231349) before the preliminary step. Thus every one of the 10^12 odd initial ordered pairs in the square passes 2000000 within 258000258 updates by the preceding argument. The maximum length is a local overshoot statistic, and the global bound is conservative. The 10^12 seed orbits were not individually run to that threshold.

The additional script last_checks.py checks the contiguous intervals, total counts of raw triples, each longest witness and the independently generated divisor counts where available. It verifies the seven mixed cycle representatives, heights and periods on the seed grid, the five mixed cycles and total number of mixed ascents for the height search, and an integer comparison for the coprime frequency. Run it with the project interpreter in this folder.

## Independent checks on the mixed class

grid_audit.py scans the 4096 square backwards by second then first coordinate. The targets are the seven representatives in grid.txt. It first checks their least periods, then initializes only these seven cells. Whenever a path hits a labeled cell it propagates the known target and distance back along that path. Each division is exact and the distance has no transient cutoff below the attained maximum. This independently reproduced every basin count. All 12582912 mixed starts hit a designated representative within 44141 steps. Seed (3933,3712) requires 44141 to reach (17,42), checked by direct replay. This is time to the chosen representative, an upper bound on time to enter the cycle.

AuditMarks.cs uses the same height cutoff 120000 as BoundedCycles.cs but walks between even-even pairs. Any orbit with an even input reaches such a pair within two steps unless it first leaves the box. The next even-even pair after a mark occurs within three steps unless it first leaves. Thus every mixed cycle in the box contains a mark. The program verifies the periods of the five known cycles and labels one mark per cycle. It then tries each mark and labels a path only after escape from the square or reaching a previously labeled mark. A new cycle would exhaust the trail array and abort the run. The mark index is (y/2-1)*60000+(x/2-1), a nonnegative unsigned 32-bit integer below 3600000000. A complete line certifies all marks were accounted for. A timeout alone would give no all-height conclusion. To repeat use

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\auditmarks.ps1
    ..\..\.local\venv\Scripts\python.exe grid_audit.py

## Audit results

AuditOdd.cs completed all five segments through 1000000. Filtered pair counts, transition counts and maxima matched OddPeaks.cs in each segment. Above that height the main search through 2000000 has raw-count checks and witness replays only. See auditodd.txt and last_checks.txt.

AuditMarks.cs completed 3600000000 marks with 7678611483 updates and longest new trail of 188 marks. See auditmarks.txt. In particular the complete mixed classification through height 120000 was reproduced by two different ways of visiting the graph. The marked trail length is not a transient bound.

## Exact mixed-grid transients

grid_transient.py uses the same reverse iteration as grid_audit.py, with a different stopping rule. It enumerates all states on the seven known cycles including those outside the seed grid. The in-grid cycle states are assigned distance zero before any traversal. Outside the square, membership in the full set of cycle states is tested on each step. Inductively, whenever a path reaches a known distance, its first entry time is that distance plus the number of transitions taken. The stored labels therefore give the exact transient to the first periodic state. The cycle membership checks also rule out intersections between the listed cycles.

All seven counts matched the prior programs. The greatest transient over all 12582912 mixed seeds with coordinates <=4096 is **44140**, attained at (3933,3712). It reaches (24,17) and then (17,42). Brent's algorithm with a separate Euclidean loop confirmed this transient and the least period 2901. See [entry-time output](grid_transient.txt). This final check reuses the reverse traversal and is not a third independent implementation of the entire grid algorithm.

    ..\..\.local\venv\Scripts\python.exe grid_transient.py
    ..\..\.local\venv\Scripts\python.exe -c "from period_audit import audit; assert audit((3933,3712))==audit((1,2))"

