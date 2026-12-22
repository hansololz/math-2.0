# Checking the two endpoint statements from Left to Solve

This add-on uses the direct proof of W(3,15) = 218. It proves both hypotheses of [the first merged reduction](https://github.com/lefttosolve2/open-math-agents/blob/ba7c801458f368fd65dc5ac5f859456c3543702b/reductions/Green14.W_3_15.R1.lean), then applies the reduction to recover the original equality. These are local checks on Lean 4.36.0. They depend on the full proof files outside the platform.

[RootReduction.lean](RootReduction.lean) uses the same definitions of the two steps and the same proof of the reduction. To avoid importing the conjecture as a declaration, the import is replaced with Connect218 and the conclusion type is written out. The original file's SHA-256 was `b58d445a638391230c61b910c2aab542dc5d9fe62d972dde2616613799c0fb68`. Two tactic style warnings from its unchanged proof are recorded in [its report](RootReduction.report.txt).

[PublicSteps.lean](PublicSteps.lean) appends either possible color to a valid prefix of length 217. In either case the direct upper bound forces a forbidden progression. It must include the new point because the original prefix was valid. Increasing progressions that include the new point must end there, so the new point determines their color. The proof translates the remaining indices and common difference back to the finite types in each step.

[ViaReduction.lean](ViaReduction.lean) applies this argument to the 19 checked cases. [See the exact declarations and axiom lists](ViaReduction.report.txt). Both top-level steps are proved without assumptions, and applying the merged reduction to them gives `Green14.W 3 15 = 218`.

## Reproduction

Use a completed direct build from Green14-independent-218.zip or a restored and compiled copy of Green14-splits-218.zip. Keep this add-on separate from the source manifest. With the build output on LEAN_PATH and an existing Lean 4.36.0 Mathlib environment, compile the following files in order in the add-on directory. Make the add-on directory itself the first entry of LEAN_PATH as well.

~~~text
lean -j1 -DautoImplicit=false RootReduction.lean -o RootReduction.olean
lean -j1 -DautoImplicit=false PublicSteps.lean -o PublicSteps.olean
lean -j1 -DautoImplicit=false ViaReduction.lean
~~~

The direct proof and the application through the reduction share all 19 checked cases. They do not require any pending pull requests or any compiled file from another contributor. Source attributions and license terms are preserved.
