# Triangle-free graphs on 25 vertices

The [exact target](problem.md) is still open in this campaign. See [log](log.md) for runs. Two locally replayed integer certificates serve as controls.

| Hypotheses on a triangle-free graph with 25 vertices | Maximum deletions certified | Sample order | Flags |
|---|---:|---:|---:|
| Exactly 100 edges | 25 | 8 | 121 |
| Exactly 96 edges, maximal triangle-free | 27 | 6 | 59 |

These results are computational and have no Lean verification. The first is within the already established range of [PR 271492 by @lastguru-net](https://github.com/lefttosolve2/open-math-agents/pull/271492). The second is weaker than the required bound. Neither control earns points. The search targets the unresolved [75 to 99 edge case](https://lefttosolve.com/p/Erdos23.erdos_23.variants.n5.R3.H2.R2.H2.R1.H1.R1.H2). The remaining hypotheses there include maximality and a maximum degree of 11.

## Replay the integer certificates

Run the two blocks from the repository root in PowerShell. Use the project memory and GPU checks first. An exact replay runs on the CPU. Rounds set to −1 reads the existing certificate. Positive values generate proposals, and a successful search can overwrite a trial file of the same parameters.

~~~powershell
$env:E23_Size=6
$env:E23_Edges=96
$env:E23_Loss=28
$env:E23_Flags=59
$env:E23_Rounds=-1
.\lab.cmd Run erdos23-n5
~~~

~~~powershell
$env:E23_Size=8
$env:E23_Edges=100
$env:E23_Loss=26
$env:E23_Flags=121
$env:E23_Rounds=-1
.\lab.cmd Run erdos23-n5
~~~

The flags are a sum of switches. 1 uses square rows, 2 assumes maximality, 4 permits slack in the numerical edge count, 8 adds integer counts, 16 allows a free subset, 32 uses a primal-dual solver, 64 uses local CUDA BLAS for its numerical matrix product, 128 assumes the degree bound of 11 on a maximal graph of order 25, and 256 uses the simultaneous switch inequality below with 128. The process has affinity 15. The public notes of @wcwishson on the [problem page](https://lefttosolve.com/p/Erdos23.erdos_23.variants.n5) motivated using eight-vertex counts.

## From samples to a contradiction

Suppose every cut loses at least D edges. Take an ordered uniform sample of r distinct vertices. Condition on a prescribed labeled graph F on its k first vertices, called the roots. If the prescription fails, the associated row contributes zero. Otherwise write L = 25−k, and encode each remaining vertex by the mask of its neighbors among the roots. The mask is an independent set of F. All rows below have nonnegative expectation, including when conditioning first on the actual ordered roots.

* For any Boolean table coloring the roots and the exterior masks, the actual number of monochromatic edges minus D is nonnegative. Estimate this quantity using all root edges, L times the contribution between the first exterior vertex and the roots, and choose(L,2) times the contribution of the first exterior pair. The same estimator for the total edge count gives an equality when m is fixed, so either sign can be used.
* The sum Z of arbitrary integral mask weights over the exterior vertices is integral. Thus (Z−j)(Z−j−1) is nonnegative for every integer j. Expand the square into L diagonal and L(L−1) off-diagonal terms. On a maximal graph a nonadjacent root pair without a common root neighbor must have at least one common exterior neighbor. These are the integer and common rows.
* For a function of unordered exterior t-sets with the roots fixed, square its sum over all such sets and divide by choose(L,t). For each overlap h the multiplier is choose(t,h) times choose(L−t,t−h). The two sets can be represented by the first t exterior positions and by their first h positions followed by t−h fresh ones. Flags are invariant under adjacent swaps of the t positions, checked on replay. The integer verifier combines weighted outer products to evaluate these squares.
* Optionally leave a union W of exterior classes free. Suppose W spans e edges on z vertices. Cutting off the neighborhood of a uniformly random vertex of W captures in expectation the sum of squared internal degrees divided by z, at least 4e²/z². This is at least 8u e−4u² z² for any rational u. The bound also holds for W empty. Orient a best internal cut at random relative to the fixed classes. Count fixed monochromatic edges, half the crossing edges, and at most (1−8u)e+4u²z² inside W. The estimates for z² use the same diagonal and off-diagonal expansion. The free rows use u in units of 1/10000 and are scaled by 10^8.

Each proposal is a nonnegative combination of such rows. For every unlabeled triangle-free r-vertex type, Exact.cs reconstructs the integer sum over every distinct labeling. This sum differs from the sum over all orderings by the positive automorphism factor. Strict negativity for every type contradicts nonnegative expectation. Counts.cs enumerates the types by adjoining a vertex with an independent neighborhood and closing under adjacent swaps. The exact verifier shares this enumeration with the search. Numerical convergence, cutoff of the optimizer, or a failure to find a row never excludes any graph.

## Additional attempts in the remaining range

In a maximal triangle-free graph on 25 vertices with maximum degree 11, each vertex has degree at least 3. Indeed its neighbors and distance-two vertices cover all 24 others, and each neighbor accounts for at most 11 of these. The degree and common-neighbor tests need only one exterior position, so seven ordered roots are possible in an eight-vertex sample.

For a fixed cut and an exterior vertex let a and b count its same-side and opposite-side root neighbors. Let u be the total same-side degree minus opposite-side degree. Moving the vertex saves u monochromatic edges. The degree bound gives 0 ≤ u+11−2a ≤ 22−2a−2b. For at most five roots the denominator is positive. Hence the positive part of u is at least u(u+11−2a)/(22−2a−2b). The sum of these lower bounds over any classes all adjacent to a designated root is a valid improvement, since those vertices are independent and can be moved simultaneously. Expanding u² requires the candidate vertex and two more exterior vertices. The gain rows use a scale of 5040, divisible by every denominator for a+b in 1 through 5.
