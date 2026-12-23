# Tests for A352923

These experiments distinguish the numerical greedy sequence from variants.
Dates, individual tool failures and resource readings are recorded in
[the log](log.md). The open target is the inequality on the two neighbours
in [the statement](problem.md). A counterexample to an auxiliary assertion
can rule out a proof method while leaving the target open.

## Generating the sequence

Every visited prefix is a downset in the inclusion order on binary masks.
If the first unseen power of two is \(H\), all seen numbers are below \(H\).
From \(x\), the greatest compatible mask below \(H\) is \(H-1-x\). If it is
already visited, every compatible mask below \(H\) has been seen and the
answer is \(H\). Otherwise start with this mask and try to clear its bits
from most to least significant. Clear a bit if the resulting number is
unseen. A seen maximum of the proposed block rules out its entire block
of suffixes. This proves that the final number is the least admissible one.
[trie.ps1](trie.ps1) stores one bit per candidate, adding pages as needed.

The greedy path is sequential. [replay.ps1](replay.ps1) uses a different
upward scan starting just past the successors of the immediate submasks,
with block skips certified by a seen upper endpoint. It found no mismatches
among the first \(2^{24}\) sources in the saved array of successors.
See [the independent replay](replay.txt) and [the original run](low27.txt).
The first 4096 transitions in the bitset implementation also have literal
controls. The large arrays live under the project-local cache.

## A failed lift

For a fixed mask \(d\), one might expect
\(f(2^n-1-d)/2^n\), rounded down, to increase weakly with \(n\).
[The profile scan](profile27.txt) found one violation through dimension 27.
Both values were checked independently in [replay.txt](replay.txt).

| \(n\) | \(d\) | Source | Position | Successor | Quotient |
|---|---|---|---|---|---|
| 23 | 18696 | 8369911 | 39169056 | 109054216 | 13 |
| 24 | 18696 | 16758519 | 78323033 | 201345288 | 12 |

## A potential whose endpoint would suffice

Let \(K>0\) have \(k\) ones. Let \(D(q)\) insert the bits of \(q\) into
the zero positions of \(K\), starting at the least significant end.
Immediately before a term of the sequence, let \(A\) be the set already
visited, \(U=\{d\subseteq K:K-d\notin A\}\) and set
\[
 e(d)=\min\{q\ge0:D(q)+d\notin A\},\qquad
 P=\sum_{d\in U} 2^{e(d)}.
\]
The proposed inequality is \(P\ge2^k\) **immediately before every visit to
a submask of \(K\)** up to and including \(K\) itself. At the initial zero
it is an equality. At \(K\) only the empty mask remains, so the inequality
would give the stronger successor bound in [Compression.md](Compression.md).
Intermediate times between those visits can have smaller values.

For \(K=M=2^n-1\) the columns are just arithmetic progressions of step
\(N=2^n\). A low term \(x<N\) followed by a low term exchanges two unit
contributions. Indeed its opposite is still unseen and no positive row of
its own column could have occurred before \(x\). If instead the successor
is high with quotient \(q\), the low term removes \(2^q\) by the first missing
row rule. A high term can change the potential only when the next term is low,
since otherwise its low opposite has already occurred. If the last high term
is \(hN+z\), the rise is \(2^{e_{\rm new}(z)}-2^h\) if it fills the first gap,
zero otherwise. This is the update in [trie.ps1](trie.ps1). The power and
sum caps are guarded. Each completed width has a check against the final
value \(2^p\). The quantity can fall locally. At \(n=5\) the excursion
\(27,68,35,28\) changes it from 38 to 36.

For general \(K\), cap \(e(d)\) at \(k\), which preserves the truth of the
inequality. The [GPU sweep](cuts.py) uses the positions inverted by
[positions.ps1](positions.ps1). In each complementary pair the earlier
low visit has zero net change. Each subsequent increase in its column occurs
when the last member of a required initial segment is seen, until the other
low member removes the entire weight. Summing the resulting events in time
order gives the minimum at low visits. Each event belongs to one pair, so
parallel threads writing updates for distinct pairs have disjoint destinations.
The total weight never exceeds \(2^{2k}\), and the reductions use signed
64-bit integers.

For pruning, if the first \(k\) compatible candidates have all occurred
before the leading power of two of \(K\), the empty column then suffices.
Before that power, no complementary pair can have both members seen.
Each such pair contributes at least two. The retained cases and this
pruning covered all \(1\le K<2^{22}\), with no failure at a low visit.
CPU controls included every \(K<2048\), including the pruned ones.
See [small masks](cuts13.txt) and [large masks](cuts22.txt).

## At the start of a long excursion

[reserve.py](reserve.py) also examined the value immediately after
deducting \(2^{e(d)}\) for an exact departure, when \(x=K-d\ne K\),
\(0<e(d)<k\) and \(f(x)=D(e(d))+d\). Here the successor has all the
missing bits of \(K\). No submask of \(K\) is eligible on the next
step because every submask of \(x\) is already visited.

For masks below \(2^{22}\) the [deficits](reserve22.txt) among the
retained cases were two units at the first such departure for
\(K=2^n-1,\ 3\le n\le22\), and four units at the second one for
\(K=15\), the step \(11\to36\). The control included every mask of
width at most eleven. The computation at this intermediate point is a
different test from measuring only at low visits. The observed recovery
at the next low visit does not by itself explain any later recovery.

See [Excursions.md](Excursions.md) for the formal estimates, including
a sufficient condition counting only runs of at least two high terms.

## Relaxing the greedy choices

The following are **different sequences**. They all start at zero and one,
always preserve the visited downset and select the first eligible high
quotient. For width 11, keep the exact greedy rule except on transitions from
a high nonmultiple of 2048 to a number below 2048. On these transitions
prefer zeros in bit priority order \(0,10,1,3,2,4,5,7,9,8,6\), most important
first. This selects a minimal unused mask under submask inclusion.
Every multiple still takes the least unused low term if one remains.

| Choices | Position of 2047 | \(m\) | \(p\) |
|---|---|---|---|
| Original sequence | 7252 | 11 | 12 |
| Modified returns | 6933 | 10 | 9 |

The second row violates the proposed inequality for this relaxation.
[return_witness.py](return_witness.py) is a standalone CPU checker with
[output](return-witness.txt), independent of the GPU search in
[returns.py](returns.py). All transitions from a low source remain numerically
greedy, including strict successor growth on low submasks. This rules out a
proof using those conditions alone.

A separate example concerns the stronger successor conjecture. At width 8,
replace just the return from 267 to 116 by 267 to 212. Then resume the
ordinary greedy rule. This puts 255 at position 740 with \(m=8,p=7\).
The modified path has strict successor growth under inclusion for **all**
sources through 255. This therefore separates the stronger conjecture
from the original target in a model with one changed return. See
[single.py](single.py) and [results](single12.txt).

[double.py](double.py) extended the test to pairs of changes on returns,
requiring strict successor order on submasks. At width 12 the search
recorded 80,472,542 pairs after pruning. Of the 11,486,924 admissible
pairs, three had a small successor and all three met the predecessor
bound. See [double12.txt](double12.txt) for the run, subject to the
precise pruning in the script.

[width_witness.py](width_witness.py) checks a second modified sequence
at width 11. It keeps the shortest available binary length even at a
modified return. Only returns from high nonmultiples can be changed.
The seed 64107 in mode 52 of [vary.py](vary.py) changes 511 decisions,
giving position 6383 with both neighbours too small, again 10 and 9.
The [independent check](width-witness.txt) includes the quotient conditions
across widths and all earlier targets. It also detects 653 failures of
successor order on inclusions outside the low sources. Thus this test
preserves a different set of conditions from the one-change example.

## Recovering order from local comparisons

Keep the edges with at least one endpoint below \(N=2^n\), writing \(g\)
for a proposed partial successor map. Include \(0\to1\). Here is one
necessary two-sided test. If \(x\) and \(w>0\) are disjoint and \(w<g(x)\),
then \(w\) had to occur before \(x\). At the visit to \(w\), the still
available \(x\) forces \(g(w)\le x\). All these edges belong to the partial
map. For \(x<N\) the bound gives a low output, and for \(x\ge N\) the
condition \(w<g(x)\) gives a low input.

[The inverse assignment](inverse.py) keeps every actual edge touching
a number below \(N/2\) and all true edges from low to low. The domain is
closed under submasks, and the proposed successor is injective and strictly
increasing on submask inclusions. All the column tests through width \(n\)
hold. In dimensions 5 to 12 this allows both neighbours to be too small
[even when the rise criterion holds at width \(n\)](inverse-full.txt).
The first example would take 23 after 64 despite 22 still being available.

Imposing the two-sided test as well leaves [a different example](stable5t.json)
in dimension 5, with \(m=3,p=4\). It admits distinct sample times respecting
submask precedence, required earlier visits, adjacency of the specified
edges and the low versus high cuts. Those times put 256 before 128. This
is impossible in the actual greedy sequence since each new power of two
precedes every larger number.

In [dimension 8](corner8-5.json), even requiring each power to return
strictly below the target when some larger source returns low still
allows \(m=6,p=7\). Every true edge with an endpoint below 224 and every
true low to low edge is kept. This example passes the two-sided test, but
would require \(2048\to227\to512\). The power 512 must come first.

[map_check.py](map_check.py) verifies the examples directly with no solver,
including the rise criterion at all widths through \(n\). See [its output](maps.txt).
The searches used [stable.py](stable.py) and [comparisons.py](comparisons.py).
The maps are obstructions to these specific tests. None is a prefix of
the greedy sequence.
