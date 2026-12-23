# Testing infinitely many masks by listing the possible neighbours

For a central word \(K=c(s)\) with \(k\) occupied bits, let
\(D_K(q)\) list the numbers disjoint from \(K\) in increasing order,
starting at \(D_K(0)=0\). Let \(o_K(y)\) denote the index of a compatible
word \(y\) in that list. For \(K=2^k-1\), this index is \(y/2^k\).

**With \(1\le k\le30\) and no upper limit on \(K\)** the computations give
\[
             o_K(c(s+1))\ge k,\qquad o_K(c(s-1))\ge k-1.                     \tag{1}
\]
In fact, for \(1\le k\le29\) the smallest successor index among words of
weight \(k\) is exactly \(p(k)\) from [the all-ones table](Enumeration.md).
The minimum predecessor index is \(m(k)\) except for \(k=3,15,16\),
where the minima are respectively \(3,17,17\). For example \(11\)
and \(14\) each have predecessor index three, while \(7\) has index four.
These are finite computations combined with the reduction below. They
have no Lean certificate. [Uniform.md](Uniform.md) gives a weaker
bound with no restriction on \(k\).

## A finite set containing every possible violation

Fix a threshold \(1\le B\le31\). For \(q<B\), the word \(D_K(q)\)
is obtained by inserting zero bits at the \(k\) occupied positions of
\(K\). Thus a candidate neighbour \(y=D_K(q)\) has the same weight as
\(q\), at most four, and \(y\le (B-1)2^k\).

Write the positions of its set bits as \(p_0<\cdots<p_{r-1}\), counting
from zero. Compressing away \(k\) places moves the \(i\)-th one no
farther down than \(\max(i,p_i-k)\). Hence it suffices to retain only
\[
                    \sum_{i=0}^{r-1}2^{\max(i,p_i-k)} < B.                \tag{2}
\]
These positions are strictly increasing. They are simultaneously
attainable by using the first \(k\) zero positions of \(y\) for \(K\).
Alternatively, begin with each \(q<B\) and move its ones up by a weakly
increasing sequence of displacements between zero and \(k\).
The displacements are precisely the cumulative numbers of inserted
zeros before each one. Unused zeros can be inserted above the last one.

For every retained \(y=c(i)\) find its two actual neighbours. Injectivity
ensures there are no other occurrences. For a successor test, only
\(K=c(i-1)\) is relevant, and for a predecessor test only \(K=c(i+1)\).
Ignore candidates whose actual centre has the wrong weight. For \(i=0\)
only the predecessor test at \(K=1\) applies. The zero placeholder on
the other side has weight zero. This argument covers central masks with
arbitrarily high bits.

## Evidence and reproducibility

[sparse.ps1](sparse.ps1) uses two methods of finding the least available
word, described in [Enumeration.md](Enumeration.md). It checks the first
8192 choices by literal search and saves the positions and neighbours
of all words of weight at most four. Both [descending](sparse-m29.txt)
and [bracketing](sparse-b29.txt) scans passed through index **5050954020**
and agree byte for byte, including 52955 sparse records. Their SHA256 is
\(\texttt{5CBF915F3BD4241B4997D6E84C43556D94DAE7F3771684FCF0D39D9C10E9617A}\).

[sparse_audit.py](sparse_audit.py) uses (2).
[sparse_inverse.py](sparse_inverse.py) generates all displacements,
checks the proposed centres by reinserting bits and compares the results.
See the [first audit](sparse-audit29.txt) and the [second](inverse29.txt).

* At weight 29, all 52925 possible neighbours for \(B=29\) are present.
  Neither direction has an index below 29. The all-ones mask attains
  successor index 29.
* For \(B=30\) there is one missing candidate at this cut,
  \(y=29\cdot2^{29}=15569256448\). Its minimum index from (2) is 29.
  Achieving 29 requires compressing the lowest set bit of \(y\) to
  position zero. Thus all 29 occupied places of \(K\) must lie below
  that bit, forcing \(K=2^{29}-1\). Its predecessor is \(30\cdot2^{29}\).
  This settles the remaining predecessor minimum. The omitted word
  was reached one step after the cut in the [longer scan](numeric30.txt).
* At weights through 28, the second audit includes an attaining witness
  for each minimum. Thresholds with missing candidates are explicitly
  marked incomplete and lowered before drawing conclusions.

Run the audits from the project root using the stored data.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
.\.local\venv\Scripts\python.exe "$d/sparse_audit.py" sparse-m29.txt sparse-b29.txt 29 29
.\.local\venv\Scripts\python.exe "$d/sparse_inverse.py" sparse-m29.txt sparse-b29.txt 29 29
~~~

## Extending the calculation to 30 set bits

An additional [sparse scan](numeric30.txt) records the same data
through \(s_{29}\) and continues through at least index 10103773353.
The [extended audit](wide-sparse.txt) checks that all **59536** possible
neighbours at weight 30 with index below 31 are present. None has
the required centre. Thus both indices are at least 31 for every
mask of weight 30, and the all-ones word attains 31 on the right.
The same data cover every candidate below 16 at weight 31.

The [checker](wide_sparse.py) also starts at size one or two and
iterates (2) of [Uniform.md](Uniform.md) backwards with
the [colex capacity](Colex.md) in each dimension. It checks a
lower bound of 14 for weights 32 through 39. At 40 and above the
uniform estimate alone suffices. In particular for every \(k\ge1\)
the right index is at least \(\min(k,14)\) and the left index at
least \(\min(k-1,14)\). The extension also gives the two remaining
last-width tests with \((q+1)2^r=14\) in the notation below.

### A separate bound on the values of the neighbours

For \(1\le k\le25\) the same scan gives
\[
             c(s+1)\ge k\,2^k,\qquad c(s-1)\ge(k-1)2^k.
\]
It tracked the two ordinary numerical minima for each centre weight.
At index 10098960666 the word \(30\cdot2^{30}\) went to 1073741815.
All smaller nonnegative numbers were compatible and therefore had
already appeared. This edge agrees with the separate
[trie run](rows31b.txt). Both centres adjacent to every such smaller
word had been reached by that index. This suffices since
\(25\cdot2^{25}=838860800\). The [numerical audit](numeric-cutoff.txt)
also checks the available overlapping minima from the
[independent GPU reduction](numeric-gpu.txt) over the saved low edges.
For weights 26 and above, a false condition in this report means
the certified cutoff does not reach the requested bound.

### Limit of this particular run

The extra scan stopped with an array bounds error before completing
width 30. It reserved storage for words below \(2^{35}\), while the
predecessor of \(2^{30}-1\) is exactly \(2^{35}\). Its completed
records and the minima emitted on exit are used only up to the
cutoffs justified above. The two full enumerations through width 30
in [Enumeration.md](Enumeration.md) used different runs.
The storage range in [sparse.ps1](sparse.ps1) is now doubled at width
30. Both new upper addresses were checked and a run with the new
allocation through width 16 matched the earlier control byte for byte.
The full additional scan was not repeated with this change.

~~~powershell
$d = 'campaigns/oeis-a352923-greedy-disjoint-binary-masks'
.\.local\venv\Scripts\python.exe "$d/wide_sparse.py" numeric30.txt
.\.local\venv\Scripts\python.exe "$d/numeric_audit.py" numeric30-report.txt numeric30.txt 29
~~~

## Which sparse words can jump above a power of two?

For \(N=2^n\), write \(x=qN+d\) with \(0\le d<N,\ |d|=r\).
Put \(K=N-1-d\). If \(f(x)\ge N\), then \(K\) must already have
appeared, since it would otherwise have been an eligible low choice.
Here \(n\ge1\) ensures \(x\ne K\). Consequently \(f(K)\le x\), since
\(x\) was available at \(K\), and
\[
        o_K(f(K))\le o_K(x)=(q+1)2^r-1,\qquad |K|=n-r.
\]
This bounds the possible widths for each fixed \(q,r\). In particular
the [35% theorem](Arbitrary.md) cuts the search off once
\(7(n-r)\ge20((q+1)2^r-1)\) and \(n-r\ge2\). The [colex estimate](Colex.md)
reduces the search further.

For \(q=0\) we obtain the **last** width at which any such jump can occur
for each of the following weights.

| Weight | Last width | Witness \(x\to f(x)\) |
|---:|---:|---:|
| 1 | 2 | \(2\to4\) |
| 2 | 5 | \(24\to33\) |
| 3 | 10 | \(896\to1025\) |

[sparse_escape.py](sparse_escape.py) checks all masks for the finite
part. See [the output](escape28.txt). For weight four the last observed
jump is \(491520\to524335\) at width 19. The colex estimate alone rules
out widths above 41. [small_returns.py](small_returns.py) and
[its output](small-returns28.txt) give the last width and witnesses
for every \(q,r\) with \((q+1)2^r\le13\). The applicable upper limit
in that calculation is determined before scanning the words.

## A timing check on all immediate submasks

For \(j=1,\ldots,k\), let \(t_j\) be the first time at which all of
\(D_K(0),\ldots,D_K(j)\) have appeared. For \(k\le22\) all possible
such words have occurred by index 28102050, before the cut at width 22.
Every sequence term through this cut is below \(2^{27}\).
If \(K\ge2^{27}\), at most one of its one-bit deletions can be below
\(2^{27}\). Thus any case with more than \(j\) deletions strictly
before \(t_j\) must have \(K<2^{27}\).

[all_facets.py](all_facets.py) tests that range using the position
array of [facets.py](facets.py), with CPU controls and the two sparse
files. It suffices to test indices at which the running maximum \(t_j\)
increases, since the allowance \(j\) increases otherwise. The
[GPU results](all-facets.txt) give only the two exceptions in
[Timing.md](Timing.md), now for arbitrary positions of up to 22 bits.
A stronger condition requiring each early deletion to be one of the
\(j\) highest occupied positions already fails at \(K=11,j=2\).
