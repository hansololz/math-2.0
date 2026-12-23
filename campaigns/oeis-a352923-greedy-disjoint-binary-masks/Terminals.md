# The last high terms of a run

Fix \(N=2^n\), \(M=N-1\). Look at consecutive \(x,y,z\) with \(x,y\ge N\)
and \(z<N\), through the visit to \(M\). Write
\(x=aN+u,\ y=bN+v\), with \(0\le u,v<N\). Thus this is the end of a
run with at least two high terms. Its beginning is described in
[Excursions.md](Excursions.md).

## What is forced

We have \(a\mathbin{\&}b=0\) and \(u+v<M\). For the second inequality,
equality would imply \(z\subseteq M-v=u\), a submask of the earlier \(x\).
Also \(M-v\) has yet to appear when \(y\) is visited, by the return criterion.
If a smaller row \(j<b\) is still missing in column \(v\) then
\(a\mathbin{\&}j\ne0\), since otherwise \(jN+v\) would be preferred to \(y\).
In particular row zero has already been used.

If \(b\) is odd and this column has a gap, the first gap is at most \(b-2\).
Indeed \(b-1\) is a submask of \(b\) and its word must be present.
Conversely if the first gap is at \(b-1\), some bit of \(a\) lies below
the lowest set bit of \(b\), since these are the only bits gained by
subtracting one. These are necessary conditions.

At \(M-v\) the first missing row is the quotient of its successor.
When the missing row there is below \(b\), call the gap permanent for
this comparison. This can only happen if there was already a gap at \(y\).
Such extra rows can occur only at the end of a run of length at least two,
since a low source moving directly to \(bN+v\) would have preferred the gap.

## Finite observations

[terminals.ps1](terminals.ps1) scans the actual sequence and records the
first gap both at \(y\) and at \(M-v\) if needed. [The transcript](terminals28.txt)
covers \(1\le n\le28\), through position 2543827507 at width 28.
[terminal_audit.py](terminal_audit.py) compares the row totals with the
[separate profile](rows31b.txt). Through width 22 it also compares
the [GPU calculation](odd-tail22.txt) in [odd_tail.py](odd_tail.py),
which has a CPU control through 14. See [the audit](term-audit28.txt).

* Whenever \(b\) is odd, \(a=2\). This forces \(b\equiv1\bmod4\).
  There are 120000 occurrences of \(a=2,b=1\) at width 28 and another
  145 with \(b>1\) odd. In 25 of those 145, \(v+z<M\).
* When \(a>2\), one of \(a+1,a+2\) is a power of two, and
  \(a<2^{\nu_2(b)}\).
* When \(v=0\), the same strict inequality holds even for \(a=1,2\).
  Separately, the recorded visits to positive multiples of \(N\) before
  \(M\), including ones preceded by a low term, pass that inequality
  through width 30.
* Every gap is at row \(b-1\), with one exception in this range.
  At \(n=15\), \(65477,589824,32767,491520\) gives \(b=18,v=0\)
  and first missing row 15 at both checks. At width 28 there are
  1980 initial gaps, of which 1774 are permanent for the comparison.

These patterns remain conjectural for larger widths. A statement that all
gaps have size one would already fail because of the width 15 example.
