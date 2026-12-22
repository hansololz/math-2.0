# A finite localization argument and eight checked continuation trees

This is partial work on [MO 358934](https://mathoverflow.net/questions/358934/sum-and-product-game). The reduction into localization and bounded continuation and the five-turn opening come from [@sunidhiashtekar's pending PR 225672](https://github.com/lefttosolve2/open-math-agents/pull/225672). We use the updated [Left to Solve protocol](statement.lean.txt). The argument below covers the first hypothesis on paper. The finite experiments prove no universal continuation theorem.

## Why every pair reaches a finite branch

Treat each unordered pair of positive integers as an edge from its sum to its product. There is at most one edge per pair of observations, by uniqueness of the roots of a quadratic. Reversing the integers preserves all observations, truth tests and updates by induction. Hence this graph gives exactly the knowledge tests of the ordered model. A speaker knows the numbers precisely at a vertex of degree one, provided the world is still possible.

For the first five turns announce the numbers if known, otherwise announce ignorance. Pete starts. On the history of continued ignorance the deleted vertices, in order, are

1. Products 1 and the primes, since every composite also has a nontrivial factor pair.
2. Sum 4, whose only surviving edge is (2,2). Sum 5 retains (1,4) and (2,3). Every sum at least 6 has the two distinct surviving choices with smaller entries 2 and 3.
3. Product 4, since only (1,4) remains there and no other product lost an edge at the previous turn.
4. Sum 5, now reduced to (2,3). No other surviving sum lost an edge.
5. Product 6, now reduced to (1,6). No other surviving product lost an edge.

The remaining graph has exactly the composite products at least 8. Every nonisolated vertex has finite degree. The sum vertices are precisely the integers at least 6. The graph is connected, as follows.

* Sum 6 is linked to sum 10 by product 9. Sum 10 is linked to sum 8 by product 16. Sum 8 is linked to sum 7 by product 12.
* For odd s at least 9, use (1,s−1) and (2,(s−1)/2) to reach the strictly smaller sum (s+3)/2 via the shared product s−1.
* For even s at least 10, use (2,s−2) and (4,(s−2)/2) to reach the strictly smaller sum s/2+3 via the shared product 2(s−2).

All listed products survive. Strong induction therefore joins every sum to sum 7. Each product is incident to a sum, which proves connectivity.

From turn six on, report whether the speaker knew the preceding statement before it was made. This is a permitted profile-only rule. At the first such turn exactly sum 7 lost an edge on the previous update. Along a string of positive retrospective statements, the negative statement on the next turn singles out the edges from the current distance layer about sum 7 to the next.

Indeed adjacent vertices in the bipartite graph have distances differing by exactly one. Initially no layer of this graph has yet been removed. Inductively a positive answer removes the current layer's remaining incident edges, precisely its edges to the next layer. Those next vertices are exactly the ones on the opposite side that lost a possible world in that update. At a surviving vertex, losing a world is equivalent to having been unable to predict the previous claim. Thus the claim follows at the next turn, including vertices that have no remaining edge, which contribute no worlds. After a negative answer the possible worlds consist only of edges between two specified consecutive layers. Such a set is finite by finite degree and induction from a single vertex. Connectivity guarantees that every remaining world encounters its layer after finitely many positive answers. The prescribed reports are truthful, including at the negative answer.

This proves the localization assertion for the five-turn opening. It does not give a protocol after the first negative answer.

## What was verified computationally

Let j count the positive retrospective answers after the opening and before the first negative one. Each tree chooses a claim for every occupied profile from then on. All determined speakers immediately announce the numbers. An undetermined speaker chooses either ignorance or a truthful retrospective. There is a distinction between the set K of worlds satisfying all announced statements and the subset B that actually follows this history under the strategy. The protocol must work on B. It must test knowledge against K. Failing to distinguish the two can give invalid or unnecessarily pessimistic results.

| j | Unordered pairs | Maximum further turns | Maximum turns from start |
|---:|---:|---:|---:|
| 0 | 2 | 1 | 7 |
| 1 | 3 | 1 | 8 |
| 2 | 11 | 6 | 14 |
| 3 | 23 | 11 | 20 |
| 4 | 160 | 26 | 36 |
| 5 | 399 | 22 | 33 |
| 6 | 13,319 | 65 | 77 |
| 7 | 69,681 | 60 | 73 |

These are attained maxima for the stored trees. No optimality claim is intended. The first negative answer identifies j publicly, so the eight trees combine into one strategy on their union. The 83,598 disjoint pairs plus the pairs solved during the opening include every pair of sum at most 59 or product at most 217, even though no such bound is public. The pair (7,53) of sum 60 and the pair (1,218) of product 218 are outside this coverage.

## Verification and limitations

Run from the project root with the CPU affinity set by the lab or explicitly to 15 on this machine.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
.\lab.cmd Run mo-358934
.\.local\venv\Scripts\python.exe -B campaigns/mo-358934-sum-and-product-game/replay.py
~~~

The quick search in check.py is deliberately capped. Its budget failure for j=6 is superseded by subsets.py and the saved trees. To regenerate the JSON files run subsets.py with the same interpreter after checking memory. The solver shares successful supersets and failed subsets. The independent verifier replay.py needs only Python's standard library and the JSON files. It reconstructs the layers from positive integer pairs, checks each occupied profile and public update, and counts the turns to a truthful announcement. It does not rely on the searcher's pruning. Run with assertions enabled.

A null tree requires the actor to know the pair. At an ordinary node the first entry is a two-bit mask. Bit zero selects ignorance when the speaker knew the previous claim and bit one selects it when they did not. Unset bits select a truthful retrospective. The dictionary indexes the next node by claim 0 (knew), 1 (did not know), or 2 (ignorance). A pass node represents two positive retrospectives with determination taking priority. Such passes are checked for truth. These are local computational certificates, with no Lean verification or public submission. No continuation has been established here for arbitrary j. A failure on a later branch of this opening alone would not refute all protocols.
