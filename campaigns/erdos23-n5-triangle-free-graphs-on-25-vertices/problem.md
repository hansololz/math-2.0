# Erdős 23 on 25 vertices

[Left to Solve](https://lefttosolve.com/p/Erdos23.erdos_23.variants.n5), [pinned source](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/23.lean#L80), [original](https://www.erdosproblems.com/23). Accessed Dec 22 UTC. Known on site. This finite special case asks for every triangle-free simple undirected graph on Fin 25 to admit a bipartite subgraph obtained by removing at most 25 unordered edges.

~~~lean
theorem erdos_23.variants.n5 :
    ∀ (G : SimpleGraph (Fin 25)), G.CliqueFree 3 → ∃ (H : SimpleGraph (Fin 25)),
        H ≤ G ∧ H.IsBipartite ∧ (G.edgeFinset \ H.edgeFinset).card ≤ 25
~~~

For a Boolean coloring, delete the monochromatic edges. Conversely any bipartition of a subgraph can only lose monochromatic original edges. A counterexample must lose at least 26 for every coloring. A maximal triangle-free supergraph of a counterexample remains a counterexample.

## Known route

[Balogh, Clemen and Lidický, Theorem 2(b)](https://arxiv.org/pdf/2103.14179), [McKay graph catalogue](https://users.cecs.anu.edu.au/~bdm/data/graphs.html). The former is asymptotic. Use independent twin classes of size t to apply it if m >= 100, since 2m/625 >= 0.32. Any coloring of the blow-up loses at least t² times the minimum of the original by sampling a representative of every class. This observation addresses the large-order qualifier in the wiki warning and does not by itself formalize the theorem. For m <= 99 remove two successive minimum-degree vertices. Their costs on reinsertion sum to at most 6. Use the published list of 23-vertex extremizers as a lead. Checking a list does not establish completeness.

The current wiki route through R3.H2.R1.H2.R1.H2 asks for cuts on 23 vertices with losses <=19 through 87 edges and <=20 through 99 edges when the graph has no homomorphism to a pentagon. The missing sparse and dense classifications motivate looking instead for a direct small-order counting certificate over the full 25-vertex graph. See .local/lts21/e23status, e23fails, e23wiki, Erdos23.erdos_23.variants.n5agent.
