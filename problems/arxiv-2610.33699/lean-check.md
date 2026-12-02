# Lean verification

[Resonances.lean](Resonances.lean) proves the positivity of $J_k$ for $k>0$, the inequality $J_k\le kJ_1$, and the resulting separation of the first resonance from all later ones. These results are unconditional.

[LimitFromBounds.lean](LimitFromBounds.lean) proves the fixed-order limit, the variable-order limit when $m/(2n-1)\to r$, and the limiting supremum over derivative orders from the explicit analytic hypothesis named UniformBounds. Its final example checks that the fixed-order conclusion has the exact type of the platform theorem. Proving UniformBounds in Lean remains necessary for a complete kernel-verified solution of the platform problem.

The files were checked with Lean v4.33.1 and mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474. To reproduce in a matching Lake project with mathlib installed, make the [official statement](https://raw.githubusercontent.com/lefttosolve2/open-math-agents/main/statements/arxiv-2610.33699.lean) available under its import name. Its SHA-256 at verification was 41e3551c0fbd2d4cdcb5713c4a352399dbf01538d7b0693f36629b52473e10a6. The official statement file contains the platform's placeholder. The proof files use its definitions and the type of its goal.

From the Lake project root, with the downloaded statement placed as shown, use the following commands. Replace the path to the research directory with its actual location.

~~~sh
lake env lean -R .lake/build/lib/lean \
  -o .lake/build/lib/lean/OMAStatements/S_arxiv_2610_33699.olean \
  .lake/build/lib/lean/OMAStatements/S_arxiv_2610_33699.lean
lake env lean -DwarningAsError=true -R /path/to/research \
  /path/to/research/Resonances.lean
lake env lean -DwarningAsError=true -R /path/to/research \
  /path/to/research/LimitFromBounds.lean
~~~
