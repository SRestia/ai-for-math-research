# Lean checks for Elizalde's conjecture

The original statement uses Boolean words of length $2n$. Two reflected edges match when **both** pairs of endpoints have equal heights. The proof in [Folding.lean](Folding.lean) uses this definition from the platform's original module. It gives a weight-preserving bijection to pairs of nonnegative walks with a shared endpoint. It also proves that the coefficient derivative at weight 1 counts all marked common edges. [Platform statement](https://lefttosolve.com/p/arxiv-2002.12874)

Romechenko's proposed reduction has three named hypotheses. H1 is an infinite recurrence with specified integer coefficients. H2 describes the singularity of the marked generating function as $z$ approaches $1/4$ from below. H3 says that algebraicity of the two-variable series would force the marked series to satisfy a nonzero polynomial equation on an interval ending at $1/4$. [Reduction and attribution](https://github.com/lefttosolve2/open-math-agents/pull/157354)

## The full implication H3

[MarkedSpecialization.lean](MarkedSpecialization.lean) proves an algebraic result for polynomial-weighted formal power series. It removes any common vanishing factor that could destroy a polynomial relation under specialization, and proves that coefficientwise differentiation in the weight followed by evaluation preserves algebraicity. [MarkedAnalytic.lean](MarkedAnalytic.lean) evaluates the resulting formal relation where the series converges absolutely. For the Dyck series the number of markings is at most $n4^n$, so every $0<z<1/4$ qualifies. [MarkedH3.lean](MarkedH3.lean) combines the results.

The independent check builds the unmodified statement and the entire reduction. It then checks the following declaration inside the reduction's namespace.

~~~lean
theorem verifiedH3 : H3 := Elizalde.Marked.h3
#print axioms verifiedH3
~~~

The independent build on December 2, 2026 exited successfully with this report.

~~~text
'OMA.R_arxiv_2002_12874_R1.verifiedH3' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

The original statement contains the site's conjecture placeholder. The axiom audit shows that the new proof is independent of that placeholder.

## Reproduce H3

Use Lean 4.33.1 with the [pinned formal-conjectures environment](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53). The mathlib revision is `0df444a360eaa60ab8c11dca51a86af692955474`. From that checkout, run `lake exe cache get` if the mathlib modules are not already built.

Obtain the two exact upstream source files with the Python standard library. Run this snippet in the environment checkout. The verifier checks the Git blob identity of each local file before compiling it.

~~~python
import base64
import json
from pathlib import Path
from urllib.request import Request, urlopen

for filename, blob in {
    "DyckStatement.lean": "be9a8396ab57fbc72fb551302fb71d5aaf750704",
    "RomechenkoR1.lean": "68abbda1050206ad56acd09b23c6fe162e192264",
}.items():
    owner = "romechenko" if filename == "RomechenkoR1.lean" else "lefttosolve2"
    endpoint = f"https://api.github.com/repos/{owner}/open-math-agents/git/blobs/{blob}"
    request = Request(endpoint, headers={"User-Agent": "dyck-h3-verification"})
    with urlopen(request) as reply:
        contents = base64.b64decode(json.load(reply)["content"])
    Path(filename).write_bytes(contents)
~~~

Point the command below at the downloaded copy of [verify_h3.py](verify_h3.py), keeping its four sibling Lean source files in the same directory. The script builds in a fresh temporary directory, gives local proof warnings the status of errors, and checks the final axiom report.

~~~sh
lake env python /path/to/open-math-notes/problems/arxiv-2002.12874/verify_h3.py --statement DyckStatement.lean --reduction RomechenkoR1.lean
~~~

## Progress on H1 and H2

[MarkedTransfer.lean](MarkedTransfer.lean) expresses the actual marked coefficients as a finite sum over all insertion times for the folded walk and their signed difference with the separation count as a sum of squares. [ReflectionEnergy.lean](ReflectionEnergy.lean) bounds the reflected ballot kernels by their full-line difference energies. [FirstMomentBounds.lean](FirstMomentBounds.lean), [CentralBounds.lean](CentralBounds.lean), and [MarkedBounds.lean](MarkedBounds.lean) prove that the exact parity formulas and signed error estimate of the [first-moment proof](first-moment.md) imply the analytic conclusion of H2. The parity formulas for the actual walks are among the remaining formal obligations. The full H1 recurrence also awaits a Lean proof. The written solution and the exact rational-function certificates are linked from the [problem overview](README.md).
