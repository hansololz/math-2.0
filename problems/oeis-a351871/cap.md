# Mixed seeds with gcds at most three

14 December 2026 UTC. Computer-assisted arguments with separate proofs in [mixed.md](mixed.md) and [words.md](words.md). No new Lean certification is claimed.

## Results

* Any mixed trajectory with an eventual cap of three must eventually stay in the component with even-even marks 02 and 01 modulo three. Its tail consists of the return words 213 and 213211, each occurring infinitely often.
* In the other component, around mark 20, every finite string of complete first returns consists of a bounded prefix, copies of the single word W=231(211)^5, and a bounded suffix. The bounds are absolute. For seeds of height at most N **starting at such a mark**, the longest such string measured in individual gcd updates has length

      (36+o(1)) log_192 N.

* At most O(N^(17/14)) ordered mixed seeds in [1,N]^2 have their first 3 ceil(log_2 N)+5 gcds at most three. This is a bound from the start of the orbit, without allowing a free transient.

The first conclusion is necessary for a mixed counterexample of this special kind. It does not prove there is such a counterexample. Here a digit string denotes gcds, whereas a two-digit **mark** denotes two residues modulo 3.

## Reduction to return words

Recall the proof in [mixed.md](mixed.md). A mark is an even-even pair. Under the cap, the next mark is one step away with gcd 2 or three steps away with labels 2,h,k where h,k belong to {1,3}. The ranks determined by the pair modulo 4 cannot increase. The single-step case has source rank one and the other two ranks have only triple blocks. Consecutive rank-one to rank-one steps halve the nonzero integer |3(Y-X)-4|. Thus on an infinite tail one reaches a permanent rank of triple blocks. A finite string contains at most two stretches of triples and one of singles.

For clarity, here is the triple transition table. It follows by computing Z=(X+Y)/2+2, then W'=h+(Y+Z)/h and U=k+(Z+W')/k. Each odd gcd is three exactly for two zero residues modulo three. Both entries of a mark cannot vanish modulo three. After division by three allow every residue for the result. The [symbolic check](proof_checks.py) also reproduces the table.

    01 -> 02      211
    02 -> 01,02   213
    10 -> 21      211
    11 -> 20      211
    12 -> 22      211
    20 -> 12,20   231
    20 -> 01,02   233
    21 -> 11      211
    22 -> 10      211

Inside the second component the two possible returns from 20 back to 20 are 231 (symbol 0) and W=231(211)^5 (symbol 1). Leaving by 233 is irreversible within a triple stretch. The two returns at 02 are 213 and 213211. Each component has bounded initial and terminal fragments before and after its complete returns. The individual mark transitions inside each component have strictly positive growth in X+2Y, by a factor greater than 7/6 as in mixed.md. A prescribed 20 return string means consecutive complete first returns, with actual gcds and all the indicated mark conditions, including the terminal 20. It does not include any later 233 exit.

## A finite graph forcing the long return

For a modulus m coprime to 6, follow any prescribed label g by

    (X,Y) -> (Y, g+(X+Y)g^(-1)) modulo m.

At each input and at the terminal mark require gcd(X,Y,m)=1, since no prime dividing m can divide an actual gcd. For a terminal 20 mark this last check requires its gcd to obey the cap. In a bare prefix with no condition on the terminal gcd, discard the last return before applying the graph, costing at most one return. This resolves the endpoint convention in all asymptotics.

Take m=715=5 times 11 times 13. Use the 715^2 ordered residue pairs as vertices. Draw an edge labelled 0 or 1 if that whole return passes every test. The labels are choices of return length, distinct even when endpoints coincide. Every actual string projects to a directed path.

[Direct graph](cap_direct.py) and [transcript](cap_direct.txt) give 105820 vertices of outdegree zero, 279405 of degree one and 126000 of degree two. Repeat the operation of removing all sources and then removing all sinks on the remaining vertices. After 278 rounds 879 vertices remain. In particular, vertices of a given path at distance at least 278 edges from both ends survive. This follows by induction, retaining the successor for the sink test after the source removal.

For each remaining vertex compute its reachable set by ordinary graph traversal. For an edge i to j, count it as recurrent if i is reachable from j. There is at most one such outgoing edge per vertex. The recurrent vertices form eight disjoint simple directed cycles with lengths 204,65,65,55,31,30,13,11, totalling 474. Thus a path can spend only one contiguous stretch inside each such cycle. Leaving and reentering would make the exit recurrent too. Every other surviving vertex can be visited at most once. An independent calculation [by prime](cap_core.py) with [output](cap_core.txt) also excludes any branching inside a recurrent component. It takes a product with a single prime's residue graph, discards nonrecurrent edges, and collapses forced paths between branching vertices. This second test is used for the infinite-path conclusion only.

To bound the finite stretches use [cap_exit.py](cap_exit.py) and [its output](cap_exit.txt). It replays every saved cycle word from its stated vertex and checks the 474 vertices are distinct. For each nonconstant word try starting at **every** ordered residue at the specified additional prime and apply complete laps, discarding any hit of (0,0) including intermediate pairs. The surviving set becomes empty as follows.

| Start encoded as 715X+Y | Cycle length in returns | Prime | Empty by lap |
|---:|---:|---:|---:|
| 210947 | 204 | 17 | 1 |
| 17 | 55 | 17 | 6 |
| 268332 | 31 | 19 | 6 |
| 61487 | 30 | 17 | 6 |
| 116810 | 11 | 17 | 15 |

A stretch may begin and end partway around the cycle. Allowing two extra laps for these ends, its length in recurrent edges is at most the length times the last column plus twice the length. Their sum is 1727.

All three remaining cycles consist of symbol 1 alone, and project to (4,0) modulo 5. At that residue 1 fixes the pair. The other choice 0 takes it to (1,1), where only 0 is possible, leading to (1,0) with no continuation. Thus after the first visit to (4,0) there are only symbols 1 except possibly two terminal symbols. Before this visit the two peeled ends cost at most 556 vertices, the surviving nonrecurrent vertices at most 405, the five other cycles at most 1727 recurrent edges plus at most five exits. These counts, including the possible discarded final return, are comfortably covered by 3000 exceptional returns. If the path never visits (4,0) its whole length is bounded in the same way. This proves the claimed bounded-prefix and bounded-suffix structure.

## Sharp duration in component 20

By [the local word test](words.md) and [its computation](local_words.txt), W has product 192, an irreducible inverse linear part and no positive periodic point. All four required primes 2,3,13,151 pass. Thus k copies require height at least c times 192^(k/2) for large k, and can be realized at height 192^(k/2) exp(O(k/log k)).

The first bound applies after the bounded exceptional prefix. Each update increases the maximum plus one by at most a factor two, so this prefix multiplies the height plus one by at most an absolute constant. Each copy takes 18 updates. The exceptional suffix also has bounded length. This gives the upper bound 36 log_192 N + O(1).

For the converse take a realization of W^(k+1) and use its first k copies. The first gcd 2 starts an even-even mark. The next gcd 3 forces Y and Z to be divisible by 3, so X=2 modulo 3. Also Z must be odd, since Y is even. The five subsequent 211 blocks and all intermediate marks follow from parity and the table, with no extra mark during a triple because its middle gcd is odd. Each next 231 starts at 20 for the same reason. There is no earlier return to 20 inside W, because a 20 source has neither of its possible triple labels equal to 211. These are therefore actual complete long first returns. Invert the existence estimate to obtain the matching leading term.

It follows that a mixed orbit eventually confined to the cap cannot stay in the 20 component. Once confined to the 02 component, both choices there must occur infinitely often. Otherwise the gcd tail would repeat one word, ruled out by the lower bound for 213 and the prime 5 obstruction for 213211 in words.md. One can also use the previously checked Drift.alternative and Mixed.geometric.

## Bounding the count of cap-three prefixes

Let s=3/14. For a finite label string with product G assign weight G^(-s). The weights multiply under concatenation. All realizable strings of complete returns at 20 have finite total weight, since the bounded end fragments give finitely many choices and arbitrary intervening powers of W give a convergent geometric series.

For 02 again use modulus 715. On the return graph take the nonnegative matrix with entries the sums of the edge weights, using 6^(-s) for 213 and 12^(-s) for 213211. Its 321st power has maximum row sum at most 996771798371/10^12, strictly below one. The [integer verification](cap_count.py) with [output](cap_count.txt) uses upper weights 681167/10^6 and 587148/10^6. Integer powering verifies the two inequalities. Start every vertex at 10^12 and iterate weighted sums with rounding up to the next integer. Missing edges contribute zero. By induction these are upper bounds on the scaled row sums at each power. The graph is finite, so the sums over all powers converge by submultiplicativity. Counting a word more than once only increases the bound. Again one may drop a terminal return if its endpoint has not been tested.

By the table, two triple stretches, each with at most one change of component, a possible run of single 2s, at most two initial steps to a mark and bounded fragments at the ends suffice. Products of these finite total weights, with a geometric series for single 2s, bound the sum over all realizable strings stopped at complete block boundaries.

As in [mixed.md](mixed.md), for N>9 stop just after the first whole block making G>=N, including the initial steps. They have product at most 9, and each block contributes at least 2. This takes at most 2+3 ceil(log_2 N) updates, leaving the endpoint within the stated cap test. We have G<=18N. There are therefore O(N^s) distinct stopped words. For each, the initial pair belongs to an affine lattice of index G since each inverse step is integer affine with determinant of magnitude g. If the first-coordinate projection has spacing d then the vertical spacing is G/d, so the square contains at most (1+N/d)(1+Nd/G)<=1+3N points since 1<=d<=G and G>=N. This proves O(N^(17/14)).

Nothing here bounds a free preperiod. The 02 graph still contains recurrent branching. The weighted row-sum estimate bounds the number of possible starting pairs, without excluding an individual infinite trajectory.

## Independent finite verification

[Reverse audit](cap_audit.py) and [results](cap_audit.txt). For each allowed terminal state undo the word by (Y,Z) -> (g(Z-g)-Y,Y), checking the prime exclusions at every predecessor. This builds both graphs without modular division. It gives exactly the listed outdegree counts in component 20. Assign each of the saved 474 vertices to its cycle representative and delete only the specific labelled edges of the cycles. The contracted graph has 510759 vertices. Deleting vertices of indegree zero in topological order reaches all vertices. Hence there is no other recurrent edge, even one parallel to a cycle edge.

The longest path in the contracted graph has 395 edges. The prime exclusions at 17 and 19 were checked by taking every possible terminal residue pair and trying to go backward the stated number of whole laps. This yields a second proof of the absolute bound on exceptional returns. There are at most 395 edges outside the recorded cycles, at most 1727 edges inside the five excluded cycles, and at most three extra terminal returns including the possible untested endpoint. The three all-1 cycles can contribute only one long run of symbol 1 in total because the residue (4,0) rule holds independently of the cycle list.

For the 02 component the audit applies the unscaled integer numerator matrix 321 times, with a denominator (10^6)^321. Its largest row sum multiplied by 10^12 and rounded up **once at the end** is 996771798140, which is below the iterative rounded bound. The smaller number is for the rational upper weights. The actual weights are bounded above by these rational weights.
