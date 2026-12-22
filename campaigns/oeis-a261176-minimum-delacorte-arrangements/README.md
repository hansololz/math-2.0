# Delacorte search notes

The [problem](problem.md) compares the minimum objective to the record at each order. A genuine cheaper arrangement suffices to disprove it. There is no global optimality claim here.

## Exact controls

The archived grids come from Al Zimmermann's [contest report](https://web.archive.org/web/20240227065655/http://azspcs.com/Contest/DelacorteNumbers/FinalReport), including the two later records. The code reads the hexadecimal arrangements and inverse tables in [R2 by @perturbedmuffin](https://github.com/lefttosolve2/open-math-agents/blob/ed979c3eea5f2b4be639d68a6102511d31a03df4/reductions/oeis-a261176.R2.lean) as data. Every layout matches the report and is a permutation with the claimed cost under a direct sum of unordered pairs. See the source discrepancy at 11 in problem.md.

For a prime p > n put m = floor(n²/p). Two such primes cannot divide one label. Keep each family of m cells in order of its multiplier k. One may reassign primes within each fixed size class. The contribution affected is

    sum_p (p−1) E_p
    E_p = sum_{1 ≤ i < j ≤ m} gcd(i,j) ||x_{pi}−x_{pj}||².

Indeed, across different families the large prime contributes nothing to the gcd and within a family it multiplies the gcd of the multipliers. Exchanging a misordered pair lowers the dot product, so larger primes should be assigned to smaller energies. This use of sorting was also described by @ilpoli in the tracker notes. From the earlier contest layouts it recovers the entire improvement of 34 at n=20 and 12 at n=23. Each of seven individual swaps in the second change costs extra on its own.

## Searching layouts

Subtract 1 from every off-diagonal gcd weight. The removed all-pairs squared-distance sum is constant. For each label i, maintain row sum Aᵢ and weighted coordinate sum Bᵢ with zero diagonal. The exact cost change on exchanging i and j, with u = xⱼ − xᵢ, is

    (Aᵢ−Aⱼ)(||xⱼ||²−||xᵢ||²) − 2u·(Bᵢ−Bⱼ) + 2 Wᵢⱼ ||u||².

Each row k then needs only Bₖ += (Wₖᵢ − Wₖⱼ)u. Each GPU block moves 64 labels, retaining interactions with all others. Its tabu search considers every pair inside the set and permits uphill moves, with perturbations and short memory of vacated positions. The cluster variant changes prices within families while searching, removes the artificial weights when scoring the best state, then optimizes the prime assignment. It can miss good intermediate states. These are heuristic proposals. Python recomputes the true cost of any putative improvement from scratch.

## Checking joint changes

For any permutation of labels, use the identity gcd(i,j) = sum of φ(d) over common divisors. Writing M_d for multiples of d among the labels, S_d for their coordinate sum and c_d for their count, the objective is

    sum_d φ(d) (c_d sum_{i in M_d} ||xᵢ||² − ||S_d||²).

The d=1 term is constant and a singleton contributes zero. For each stored reassignment X, record the vector D_X of changes in S_d for d=2 through floor(n²/2). Store its exact cost change c(X) and a bit mask of the labels it moves. For disjoint label supports X and Y, the cost changes add except for the correction

    −2 B(X,Y), where B(X,Y) = sum_d φ(d) D_X(d) · D_Y(d).

The code checks the individual costs using this moment identity. It omits zero vectors with nonnegative cost and can discard a move if an earlier one with identical vector, no greater cost and smaller support is available. Neither omission can hide a strict improvement by at most three disjoint moves, since dropping a zero vector or replacing a dominated move preserves disjointness with the other moves.

With no improving single move, a negative triple must contain a pair with 4B(X,Y) > c(X)+c(Y). Otherwise summing the three reversed inequalities shows that twice the sum of the three inner products is at most the sum of the three costs. An improving pair also passes this filter. The GPU enumerates qualifying disjoint pairs and tests each possible third move, excluding conflicts. Scores use signed integer arithmetic and a weighted Cauchy–Schwarz bound checked before the search. The sum of the three costs plus six times the largest squared vector norm must be below 2³¹. The recorded candidate slots include conflicts and possible repeats. The exclusion is limited to this library of moves and the checks are computational.

## Results

Every order reached a minimum change of zero for individual retained moves, qualifying pairs, and the triples screened. No improvement appeared. The third-move pass tested 329,480,812,227 slots across six orders. It does not prove the OEIS table. No Lean proof was attempted.

| Order | Original and extracted moves | Retained | Qualifying disjoint pairs | Third-move slots |
| ---: | ---: | ---: | ---: | ---: |
| 18 | 11,236 | 10,435 | 214,203 | 2,235,208,305 |
| 19 | 19,645 | 18,219 | 814,325 | 14,836,187,175 |
| 20 | 18,923 | 17,622 | 649,787 | 11,450,546,514 |
| 21 | 31,420 | 30,404 | 3,509,244 | 106,695,054,576 |
| 22 | 20,587 | 19,699 | 703,677 | 13,861,733,223 |
| 23 | 33,858 | 33,201 | 5,433,634 | 180,402,082,434 |

## Reproduction

The root-relative commands below replay size 23 against the local cache. Use the respective order in the last two commands for the other five sizes. The JSON libraries are already in `.local/lts21/del<N>ops48101.json`. The archive replay reads `delarchive` and `delR2` in that directory. Run the library command only when regenerating. The existing CUDA helper is used for NVRTC compilation of local kernels. The CPU subset checks and exact direct sums are in the scripts.

```powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:OMP_NUM_THREADS = 1
$env:OPENBLAS_NUM_THREADS = 1
$homeDir = '.\campaigns\oeis-a261176-minimum-delacorte-arrangements'
.\lab.cmd Memory -PlannedGiB 2
.\lab.cmd GPU -PlannedGiB 1
.\.local\venv\Scripts\python.exe "$homeDir\archive.py"
.\.local\venv\Scripts\python.exe "$homeDir\swaps.py"
.\.local\venv\Scripts\python.exe "$homeDir\clusters.py"
.\.local\venv\Scripts\python.exe "$homeDir\library.py" 23 48101 2 0134
.\.local\venv\Scripts\python.exe "$homeDir\stream.py" 23
```
