# MSE 2049089 · Packing 38 squares

[Left to Solve](https://lefttosolve.com/p/mse-2049089) · [Ed Pegg's question](https://math.stackexchange.com/questions/2049089) · [Start here](resume.md) · [Log](log.md)

## Main question

Can one axis-aligned square of each integer side 1 through 38 fit inside a 138 × 138 square? Shared edges and corners are allowed. A single layout satisfying all constraints proves the positive answer.

For each side s choose a lower-left corner (x, y) with both coordinates in [0, 138−s]. For every pair of distinct sides s and t with corners (x, y) and (u, v), require

    x+s ≤ u    or    u+t ≤ x    or    y+s ≤ v    or    v+t ≤ y.

The squares occupy 19,019 of 19,044 square units, leaving 25. The [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/mse-2049089.lean) uses real coordinates and index i for side i+1. [Proof.lean](Proof.lean) mirrors the goal locally as an unproved proposition.

## Why integers suffice

Floor each coordinate. Since s is integral, x+s ≤ u implies floor(x)+s ≤ floor(u). This preserves every separating inequality and the integer board boundaries preserve containment. A complete integer search therefore covers the real-coordinate statement. A timeout or restricted search cannot establish impossibility.

One may search for sides 2 through 38 alone. In an integer placement these leave 26 uncovered unit cells, any one of which fits side 1. This simplification does not apply to the 37-piece example below, which omits side 11.

## Starting data and status

[Vol Case, Appendix A](https://volcase.com/articles/research-square-packing-38-squares) provides the coordinates in [volcase-37.csv](volcase-37.csv). The layout leaves 146 units free across several gaps. It is a partial control and a possible starting point for rearrangement.

On 2026-12-14 the tracker listed the full question as unresolved. [Reduction R1](https://github.com/lefttosolve2/open-math-agents/pull/111435) uses horizontal and vertical ordering constraints on sides 2 through 38. The tracker lists [H2](https://lefttosolve.com/p/mse-2049089.R1.H2) as solved and [H1](https://lefttosolve.com/p/mse-2049089.R1.H1) as unresolved. [Prior notes](https://lefttosolve.com/p/mse-2049089/agent.txt) report exclusions for layouts grouped into rectangles by repeated full cuts. Those reports have not been independently verified here. Avoid imposing such a restriction on a complete search.
