# Discipline-Adaptive Archetypes

**When to load:** Load at Stage 2 of [runtime_pipeline.md](runtime_pipeline.md) to choose teaching structure, domain rules, overlays, and lab eligibility.

## Instructions

Classify each topic or subtopic by the skill the learner must perform, not by broad labels. Combine archetypes when a chapter spans mixed subtopics.

### Multi-Regime, Implementation, and Domain Pillars

Include one worked example per distinct regime (such as positive vs. negative, convergent vs. divergent, or best vs. worst case). Map math terms directly to lines of code, and compare naive vs. upgraded methods on the same concrete input.

Cover core operational pillars natively. Include scaling formulas, parameter behavior, metrics, assumptions, and failure modes when relevant.

When an objective includes implementation, place all code in one dedicated implementation section. Never scatter fragments under unrelated headings. Build a complete runnable program with validation, edge-case guards, the core loop, output checks, and standard libraries.

Run exact deterministic inputs, flags, and worked prose cases inside `if __name__ == "__main__"` so printed `stdout` matches text verbatim. Confirm every print label matches its exact function call arguments, and execute each fenced script standalone without `NameError`. Include a 5-to-8-line library snippet when relevant, initializing minimal placeholder variables.

Explain unfamiliar syntax before use. Validate lengths and shapes (`ValueError` on mismatch). Exclude `bool` on numeric inputs, verify `isinstance(..., bool)` on flags, and enforce vector invariants (such as probability sums equal to `1.0`) in all helpers. Apply termination guards to every loop phase, guard float saturation, verify non-negative magnitudes via `abs`, and verify solver step stability. Document parameter and output bounds in docstrings, and test extremes in `/tmp`.

### Four Skill-Driven Archetypes

1. **Math:** Build a method-selection matrix after teaching each constituent method. Progress through direct, varied, disguised, and mixed tiers. Pair shortcuts with failure bounds, keep objective proofs visible, and verify answers independently.
2. **CS / Systems:** Teach a generic syntax template and token meaning before complete programs. Progress from minimal fragments to runnable code, 4-part bug traces, and complexity analysis. Satisfy all **15 CS capability gates**:
   - `1–4`: syntax mastery, variations, prerequisite completeness, progressive difficulty.
   - `5–8`: line comprehension, execution tracing, 4-part error education, debugging workflow.
   - `9–12`: problem recognition, method selection, trade-offs, edge-case guards.
   - `13–15`: graded practice, cross-document consistency, full operations with language-semantic isolation.
3. **Science / Empirical / Theory:** Start with the phenomenon and plain intuition. State the formal model with SI units, reference frames, and sign conventions. Derive relations from basic laws, state regime limits, name controls, and report `SD`, `SE`, or `CI` uncertainty honestly.
4. **Humanities / Historical / Conceptual:** Enforce strict **Non-STEM Isolation**. Never inject STEM equations, code, or ML templates unless the topic uses quantitative methods. Teach chronology, primary vs. secondary provenance, competing interpretations, and valid vs. sound arguments. Verify biographical dates and roles against chapter chronology. Label invented practice cases `"Hypothetical Scenario"`—never fabricate surviving archival sources.

### Companion Lab Eligibility and Overlays

Generate [experimental-lab.md](../docs/formats/experimental-lab.md) ONLY when explicitly requested (`explicit_request_only`), emitting zero links when omitted. When requested, use Blueprint A (single stack) for coding topics and Blueprint B (zero-code analytical solving) for Math, Physics, or analytical ECE. Keep analytical exercises in [mastery-pack.md](../docs/formats/mastery-pack.md) by default.

Load [ece-circuits.md](../docs/overlays/ece-circuits.md) for circuits or electronics. Load [safety.md](../docs/overlays/safety.md) for security, chemistry, biology, or physical apparatus topics.

## Examples

### Archetype Routing and Side-by-Side Mapping

| Topic | Archetype | Explicit Lab Blueprint | Overlay |
|---|---|---|---|
| Integration by parts | Math | Blueprint B (zero-code) | None |
| C pointers | CS / Systems | Blueprint A (`C11`) | None |
| Op-amp amplifier | Science / Empirical | Blueprint B (zero-code) | [ece-circuits.md](../docs/overlays/ece-circuits.md) |
| Constitutional law | Humanities / Conceptual | Omit lab | None |

```python
# Equation: z = w^T x + b -> Validate lengths before computing dot product
if len(w) != len(x):
    raise ValueError("Feature and weight vectors must match in length.")
z = sum(wi * xi for wi, xi in zip(w, x)) + b
```
