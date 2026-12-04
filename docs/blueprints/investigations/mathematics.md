# Mathematics Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md).

## Applicability & Shared Mathematical Contract
Applies to proofs, symbolic constructions, linear algebra, calculus, discrete math, and numerical analysis. State definitions, hypotheses, quantifiers, and domain restrictions once. **Do not** force numerical examples onto abstract proof topics or force programming tracks onto non-computational mathematics.

## Practical Realizations
1. **Analytical / Symbolic Construction:** Exact symbolic derivation, logical proof, or formal construction.
2. **Concrete Example (Numerical or Logical):** Worked exact-arithmetic example *or* concrete non-numerical logical/structural construction matching the topic.
3. **Alternative Representation:** Geometric, graphical, or second independent mathematical method showing why the result holds.
4. **Verification, Counterexamples, Boundaries & Independent Practice:** Independent substitution/invariant checks, hypothesis-relaxation tests, explicit counterexamples (plus a minimal verification snippet *only* when computation serves the objective), and coverage-driven **Independent Exploration Prompts** (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
A failed proof search is not a countermodel and does not itself establish non-derivability in a restricted rule system. Distinguish unfinished search from a proved toolkit limitation in both explanation and decision diagrams. Verify every consequential transition and boundary case (zero divisors, defective matrices, dropped hypotheses), distinguish author-derived analytical results from actually performed checks, and when verification code runs safely in an external scratch directory record `code_execution: verified_scratch` with exact output; otherwise end non-code labs with **`Analytical and manual proof review only (no code executed).`** (or **`Source and static review only; not compiled or executed here.`** if code appears without execution).

## Question-Family Workshop
Discover all major in-scope families from the parent objectives before drafting; organize activities by family rather than by software tool. For each family teach recognition cues, formula/theorem conditions, first setup, solving strategy, fully justified transformations, final answer and independent verification. Include direct, disguised, parameter-dependent, mixed-concept and advanced examination variations where the scope supports them. Compare genuinely useful methods (e.g., substitution versus parts; elimination versus matrix factorization), examination time/effort and shortcut boundaries. For proofs teach construction, quantifiers, counterexample search and proof repair; never force numerical examples or code. Include characteristic mistakes and transfer to an unfamiliar case. Use substitution, differentiation/inversion, an independent method or hypothesis checks as appropriate; a repeated calculation alone is not independent verification.
