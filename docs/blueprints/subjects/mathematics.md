# Mathematics teaching blueprint

This blueprint sets the teaching order and practical-to-theoretical balance for mathematics as the primary subject. Apply it inside the resolved master and source policy. The mathematical knowledge type and [math gates](../../../core/math_gates.md) govern notation, validity, and the working shown.

## Select the learning route & content balance

| Learner's objective or mathematical demand | Target Balance (Practical : Supporting Theory) | Lead with | Evidence of learning |
|---|---|---|---|
| **Procedural / Computational:** calculate, choose a technique, or prepare for a problem-solving exam (default for ODEs, calculus, linear algebra computations, transforms) | **~70–80% practical problem-solving / 20–30% supporting theory** | A recognizable baseline problem, a Question Recognition Matrix, and the smallest useful formula toolkit | Choose a valid method without hints, solve multi-tier problems cleanly, and verify answers independently |
| **Proof & Conceptual Theory:** prove a result or master abstract structures | **~30–50% concrete examples & counterexamples / 50–70% conceptual & formal reasoning** | Precise definitions, hypotheses, a motivating example or counterexample, and proof architecture | Pick a proof strategy, construct the argument, or diagnose a flawed inference |
| **Spatial / Geometric:** interpret geometry, phase portraits, or curves | **Weighted by computation vs. proof focus** | A verified visual or coordinate setup with scale/orientation | Move fluently between visual geometry and algebraic calculation |
| **Compact Revision:** retrieve formulas or revise quickly | **Compact retrieval balance** | Routed recognition cues, conditions, and failure traps | Recall conditions and solve a quick diagnostic check |

Mixed chapters can combine routes cleanly, but avoid turning a procedural/computational topic into a textbook proof monograph: keep only the theory that explains *when* a formula applies, *why* the method works intuitively, and *where* it breaks (collapsing optional deep derivations into `[!example]-` folds). Preserve source order in `M2`/video notes, keep exact given scope in `M4`, and respect compact density in `M3`.

## Computational & procedural chapter architecture (~70–80% practical)

For a substantive procedural mathematics chapter, organize the main note into an exam-ready problem-solving progression (integrating supporting theory inline only where it directly unlocks accuracy or method choice):

1. **Question Recognition & Method-Selection Matrix:** Open with one concrete baseline problem showing what the technique computes, then give a scannable **Recognition & Decision Table** mapping visible equation/problem cues $\to$ method choice $\to$ required pre-check/rearrangement (including a look-alike trap that needs a different method).
2. **Essential Formulas & Concise Supporting Theory:** Present governing formulas, geometric/structural intuition, and exact validity hypotheses (domain, dividing by zero, linear vs. nonlinear, constant coefficients vs. variable). Keep optional extended proofs in collapsed `[!example]- Derivation` blocks so they do not delay problem solving.
3. **Progressive 3-Tier Worked Examples Ladder:** Teach solved problems under descriptive headings (`### Worked Example — ...`) using vertically `aligned` steps and independently verified arithmetic:
   - *Tier 1 (Direct Application):* Standard textbook form matching the formula directly, showing setup, every algebraic transition, and an explicit check (differentiation, substitution, or boundary check).
   - *Tier 2 (Structural Variation / Preparation):* Problem requiring algebraic preparation, substitution, piecewise/domain handling, or nontrivial parameter sign attention before the standard method runs.
   - *Tier 3 (Exam-Style Multi-Step):* Combined or disguised problem testing method choice + execution + verification under realistic pitfalls.
4. **Alternative Methods Comparison:** Solve one representative problem using two genuinely distinct valid approaches (e.g., Integrating Factor vs. Method of Undetermined Coefficients / Variation of Parameters, or Tabular vs. Standard IBP) and state when each saves time or avoids algebra traps.
5. **Valid Shortcuts & Failure Boundaries:** Teach legitimate exam shortcuts only paired with (a) the reasoning they compress, (b) a quick worked example, and (c) an explicit **Where It Fails** boundary case. Never promote unreliable heuristic tricks without failure bounds.
6. **Common Mistakes & Error Diagnosis:** Place high-frequency student mistakes beside the decisions that trigger them—contrasting the **Faulty Move**, **Why It Breaks**, **Corrected Move**, and **Fast Sanity Check** (units, differentiation, plugging back in, limiting cases).
7. **Graded Independent Practice & Retrieval Summary:** Provide 3–5 unassisted practice problems progressing from direct drill $\to$ disguised variation $\to$ mixed exam-style (omitting method names from mixed prompts!), with collapsed `[!hint]- Hint` and verified `[!success]- Solution` blocks. Close with a compact Mental Model cheat-sheet for rapid formula, recognition-cue, and sanity-check recall.

## Proof and spatial variants

For proof construction, classify by the form of the statement and intended argument. Make the claim, quantifiers, hypotheses and strategy visible. Model how to choose and write an argument, identify where each essential hypothesis is used, and test what happens when one is dropped. Use examples and counterexamples at the intended level, including diagnosis of a tempting invalid argument and an independent proof or proof-repair problem when appropriate. A worked proof is a practical example.

When spatial interpretation is central, use an eligible visual to establish the relevant shape, position, transformation or orientation. Ask the learner to predict or read a feature and then connect it to the calculation or proof. Apply [visual requirements](../../procedures/authoring/representations.md), using a verified raster for geometric information or Mermaid for relationships such as a dependency tree. For approximation, distinguish the exact relation, the approximation and its error or validity regime.
