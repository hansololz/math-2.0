# A tree of returns to low terms

For \(N=2^n,\ M=N-1\), write \(f\) for the greedy successor.
At each low term \(x<M\) let \(z\) be the next low term and \(y\) the term
immediately preceding \(z\). Set the parent of \(x\) to \(M-(y\bmod N)\).
This includes consecutive low terms, when \(y=x\).

By [the return lemma](Timing.md) the parent is still pending after \(y\).
Thus it occurs at or after \(z\). Every vertex except \(M\) has exactly one
parent and all parent edges go forward in time. This is a tree rooted at
\(M\). The number of children of \(M-d\) is
\[
       g(d)=\#\{q\ge0:f(qN+d)<N\}.
\]
Indeed every low term except zero ends exactly one of these intervals.
In particular \(\sum g=N-1\). Each set of pairs \((q,d)\) so counted is
closed under deleting bits, by successor monotonicity. For a fixed \(d\),
the set of rows counted is exactly the set visited before \(M-d\).
They may have [gaps](Terminals.md).

## A failed subtree bound

Let \(T(x)\) be the number of vertices below and including \(x\) in
the tree, and \(b(x)\) its number of children. The inequality
\(T(x)\le2^{b(x)}\) fails away from the root. At width 5, vertex 28
has children 3 and 27. Vertex 27 has children 4 and 11, and 11 has
the single child 20. Thus \(T(28)=6>4\). This is a failure of the
proposed local induction. The root has 32 vertices in its subtree.
The [small checker](tree_size.py) reconstructs the tree from the actual
path and counts subtree failures.

## A projection that fails

Suppose we track just the low terms and the two ends of every run of
high terms. Impose the extra simplification that in each column the
occupied rows form an initial segment while its opposite is pending.
This is an idealized game, since gaps do occur in the sequence.
Use \(U=\{d:M-d\text{ pending}\}\) and heights \(h(d)\) of those segments.
Initially \(U=[0,N)\), \(h=0\), and the current low is \(M-d=0\).

Remove the current \(d\) from \(U\), stopping instead if \(d=0\).
In the following list \(q=h(d)\) is taken before removal.

1. If \(q=0\), increment the height at \(v=M-d\). This records the low
   term itself. Its opposite was pending since column \(d\) was empty.
2. Otherwise take the numerically first \(w\subseteq d\) with \(h(w)=q\),
   using the heights before removal. The first high term is \(qN+w\).
   If \(w\ne d\), this run is isolated. Set \(v=w\) and increment \(h(v)\).
3. If \(w=d\), pick a pending \(v\) of positive height whose proper
   submasks all have strictly greater height. End the run with \(h(v)N+v\),
   then increment \(h(v)\). This freedom in choosing a return discards
   the evolution from one high term to another.

In every case the next \(d\) is the **largest** member of \(U\) containing
\(v\). This is precisely the least compatible pending low. The corner
condition in step 3 preserves closure under submasks. Step 2 has the
same property by minimality of \(w\). At the last low \(M\), \(h(0)\)
is its successor quotient and \(h(0)-1\) its predecessor quotient.

[tree_game.py](tree_game.py) explores these rules with bit sets.
[The run](tree-game.txt) exhausted the game through width 6 and reached
its state limit at width 7. [tree_scan.py](tree_scan.py) samples choices
with a deterministic GPU search and scalar CPU controls. Results for
[7](tree7.txt), [9](tree9.txt), [10](tree10.txt) and [11](tree11.txt)
include failures at 10 and 11. The additional [restricted tests](tree-r11.txt)
change permitted returns and can run out of moves, encoded as 255.

| Width | Mode | Seed | Choices | Predecessor | Successor |
|---|---|---|---|---|---|
| 10 | 65536 | 3298544 | [trace](choices10.txt) | 8 | 9 |
| 11 | 65536 | 18962 | [trace](choices11.txt) | 9 | 10 |

[tree_check.py](tree_check.py) replays the saved choices with a literal
least unused scan and tests submask closure whenever a word is inserted.
It checks the initial segment condition even on inserted words in
columns that are closing. Every transition touching a low term is
numerically greedy. [The replay](tree-check.txt) also shows why these
are not counterexamples to A352923. At width 10, the first shortcut
would move directly from 1793 to 1160 whereas the actual next term is
2048. Even disjointness can fail on the shortcuts. A proof based on
these low choices alone must use additional constraints on the high runs.

## Average heights on an initial interval

Set \(b(d)=\lfloor f(M-d)/N\rfloor\). Unlike the game this calculation
uses the actual greedy sequence. One might hope for
\[
       \sum_{d<2^k} b(d)\ \ge\ (n-k)2^k,\qquad 0\le k\le n .
\]
At \(k=0\) this gives \(p\ge n\). Even \(k=1\) would suffice because
\(b(1)<p\). [prefix_mean.py](prefix_mean.py) tests every \(k\) through
width 27 on the GPU with CPU controls through 15.
[The first failure](prefix-mean.txt) is at \(n=25,k=17\), where the
sum is 1048408 and the proposed lower bound is 1048576. The separate
[bracket scan](bracket.ps1) with the optional means switch reproduced
every sum at this width. For \(g\) in place of \(b\) it found
[1049105 at this particular index](means25.txt).

Replacing \(b\) by \(g\) also fails. At \(n=26,k=17\), the sum of
the \(b\) values is 1175153, and the proposed lower bound is 1179648.
There are just 959 [extra rows over all columns](term-audit28.txt).
Since \(g(d)-b(d)\ge0\) counts these extras, even their full contribution
would leave a deficit of 3536. This rules out a uniform estimate of this
form. The proposed estimates for \(k=0,1\) remain open here.
