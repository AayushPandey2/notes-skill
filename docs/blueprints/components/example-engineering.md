# Worked Example & Exercise Engineering

## Purpose

Select example values and progression **deliberately** so examples expose the governing mechanism instead of accidentally hiding it.

## 1. Seven Deliberate Example Purposes, Completeness & Validity Gate

Select examples by educational function—introducing an **early representative concrete example near the beginning** of abstract topics before heavy theory or formal mathematics (never starting with an example requiring untaught concepts or repeating identical numeric substitutions without new insight):

| Example Purpose | Required Pedagogical Effect |
|---|---|
| **Initial intuitive** | Establish the basic idea early through an accessible real-world situation |
| **Simple mathematical** | Introduce relevant quantities and calculations without cognitive clutter |
| **Complete representative** | Demonstrate the full central mechanism under standard conditions |
| **Contrasting (parameter behavior)** | Hold data fixed and change one condition (parameter magnitude, scaling, uniform vs. weighted rule, assumption, input encoding, or operating validity) to expose *why* behavior or decisions flip |
| **Boundary** | Test limiting, degenerate, empty, tie, or threshold-edge behavior |
| **Failure** | Demonstrate an incorrect method, violated assumption, numerical instability, or unsuitable regime |
| **Transfer** | Require applying the governing principle to a different problem or context |

**Adaptive worked-example architecture & structured data:** Present substantial worked examples under descriptive ordinary headings (`### Worked Example — <Concise Focus>`) per [authoring_rules.md](../../../core/authoring_rules.md) and [math_gates.md](../../../core/math_gates.md) rather than trapping long calculations inside oversized callout boxes (reserve `[!example]` callouts for short focused demonstrations). Select the example layout from the **Adaptive Worked-Example Structure Matrix** in [math_gates.md](../../../core/math_gates.md) (e.g., *context/calculation/result* for simple substitutions, *data/formula/steps* for multistep problems, *initialization/state trace/termination* for iterative algorithms) rather than forcing identical labels onto every example, and state each parameter or dataset **once** without duplicating inputs across title, problem statement, `Given`, and calculation setup. Present multi-observation datasets sharing the same schema as compact right-aligned Markdown tables for fast lookup (using matrix notation when matrix operations are the focus). Place misconception counterexamples contextually right where confusion arises rather than postponing all warnings to a final section.

**Example Validity Gate (verify before drafting around any worked example):**
1. The example actually demonstrates the intended property with **complete preprocessing and initial-condition contracts**. For instance, in KNN feature scaling: compare Query `(30, ₹50,000)` against Candidate A `(20, ₹50,100)` and Candidate B `(29, ₹55,000)`. Unscaled Euclidean distances pick **A** (`≈ 100.50` vs. `≈ 5000.00`). With **training-fitted feature ranges** (`Age range = 20 years`, `Income range = ₹60,000`) applied to the query and candidates, range-normalized distances become A `= √((10/20)² + (100/60000)²) ≈ 0.5000` vs. B `= √((1/20)² + (5000/60000)²) ≈ 0.0972`, flipping the nearest neighbor to **B**. Different fitted ranges can yield different neighbors, so fitted parameters are part of the example.
2. Verify exact arithmetic and enforce **Numerical Precision Consistency** ([math_gates.md](../../../core/math_gates.md)): preserve full-precision intermediates, round only displayed numbers to consistent decimal places, use `\approx` (never `=`) for rounded values, never feed rounded display numbers forward into subsequent steps unless teaching manual rounding, and independently verify important numerical values.
3. Simplicity does not conceal the central mechanism or assumptions.
4. Values, equations, signs, and conventions remain strictly consistent across prose, equations, code, and visuals—verify worked traces against the canonical model-to-example consistency procedure in [math_gates.md](../../../core/math_gates.md).
5. **Adaptive iterative, summary & unseen-inference completeness:** For sequential or iterative algorithms (such as update loops, gradient descent steps, iterative root-finding, or state transitions), explain the **first meaningful iteration and the first occurrence of each distinct state transition** (such as the first update or branch change) with full step-by-step arithmetic, then summarize repetitive routine subsequent iterations in compact **iteration-level state summary tables** (splitting into separate prediction and parameter traces if a combined table grows too wide) while still expanding unusual or boundary cases. Trace **at least two rounds/iterations** whenever one round cannot show how updated states feed into recomputed predictions/errors, separate unseen-observation inference into its own `#### Prediction on an Unseen Observation` subsection (`Input` $\to$ `Score` $\to$ `Output` $\to$ `Decision`), check all relevant decision branches, and close with a **Final Iteration / Convergence Summary Table** containing the **complete post-update objective/loss value for every listed iteration (including the final one)** while preserving the preceding calculations and explicitly separating continuous loss reduction from fixed-threshold discrete predictions (using a supported Mermaid chart only when verified and host-supported—never a Python-generated plot or generic web chart misrepresented as the example's trace).
6. **Continuous running examples & independent transfer:** For substantial interconnected topics, consider carrying one consistent **running example** across units (preserving values, notation, assumptions, and intermediate results) alongside additional independent examples for transfer beyond the original setup—never forcing a running example onto topics where it adds no benefit.

A worked trace, a controlled contrast and a transfer check often answer different questions. Reuse the same dataset when this isolates a changed condition. Add a second example when it teaches a new consequence, tests a failure boundary or gives the learner independent practice. Specify scoring, preprocessing and relevant tie handling. Compute and inspect both outcomes before choosing a contrast. If the result does not distinguish the mechanisms, revise the values or state what stayed the same and why.

## 2. Progressive Example Support (Guidance Fading)

For substantial problem-solving topics (without forcing this progression onto every minor concept), fade scaffolding gradually using collapsible `[!hint]-` and `[!success]-` blocks appropriately:
**(1) Fully worked example $\to$ (2) Guided example $\to$ (3) Partially solved problem $\to$ (4) Independent application** (without false numeric percentages).
