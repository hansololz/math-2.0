# MO 358934 | Sum and product game

[Original by Thomas](https://mathoverflow.net/questions/358934/sum-and-product-game), edits 1-3 read Dec 22 UTC. Use Edit 2. The author's cycle only excludes repeated ignorance.
[Left to Solve](https://lefttosolve.com/p/mo-358934) and [statement](statement.lean.txt), retrieved from the local branch snapshot of open-math-agents. Public revision [58a2b878](https://github.com/lefttosolve2/open-math-agents/blob/58a2b878f6bd0280a4e66253ef9aa525b3cd563b/statements/mo-358934.lean) excludes direct use of the numerical observation in choosing messages.

## Exact target

Existence of a single protocol that determines the pair for every ordered world of two positive integers in finitely many truthful turns. P sees product, S sees sum. P starts, turns alternate. Knowledge is unique pair up to swap among all possible worlds with that observation. Starting from the entire space, retain every world satisfying the last announced claim. Available claims are knowledge, ignorance, prior knowledge of the previous claim or its negation (the latter two unavailable initially). Prior knowledge compares to all worlds in the speaker's information cell before the last update. Choice depends only on public history, state, role and the two knowledge statuses. Success means announcing knowledge at a finite turn with every turn through then legal. The pinned update uses truth of the claim alone. Check the difference from any stronger informal inference when drawing conclusions.

## Existing routes

[PR 225672](https://github.com/lefttosolve2/open-math-agents/pull/225672) proposes a positive reduction via localization and continuation. Neither a general solution nor an exclusion of a cycle invariant. Research status unknown.
