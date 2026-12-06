# Discipline-Adaptive Archetypes

**When to load:** Load at Stage 2 of [runtime_pipeline.md](runtime_pipeline.md) to choose teaching structure, domain rules, overlays, and lab eligibility.

## Instructions

Classify each topic or subtopic by the skill the learner must perform, not by broad labels. Combine archetypes when a single chapter spans mixed subtopics.

### Multi-Regime and Side-by-Side Rules

Include one worked example for each distinct regime (such as positive vs. negative, convergent vs. divergent, or best vs. worst case) instead of repeating one easy case.

When teaching code alongside formulas, map math terms directly to lines of code. When upgrading a naive method, compare the baseline and upgraded method on the same concrete input.

### Four Skill-Driven Archetypes

1. **Math:** Build a method-selection matrix unlocked only after teaching each constituent method. Progress through direct, varied, disguised, and mixed worked tiers. Teach valid shortcuts paired with explicit failure bounds. Keep derivations, quantifiers, hypotheses, and counterexamples visible when proof is an objective. Verify answers with independent checks.
2. **CS / Systems:** Always teach a generic syntax template and token-by-token meaning before complete programs. Progress from minimal single-operation fragments to runnable code, 4-part bug and edge-case traces, and complexity analysis. Run standalone code in `/tmp` scratch when safe runtimes exist; otherwise label `Static review only; not executed.`. Satisfy all **15 CS capability gates**:
   - `1–4`: syntax mastery, syntax variations, prerequisite completeness, progressive difficulty.
   - `5–8`: line-by-line comprehension, execution tracing, 4-part error education, debugging workflow.
   - `9–12`: problem recognition, method selection, trade-off comparisons, edge-case guards.
   - `13–15`: graded independent practice, cross-document consistency, full operation coverage with language-semantic isolation.
3. **Science / Empirical / Theory:** Start with the physical or biological phenomenon and plain intuition. State the formal model with SI units, reference frames, and sign conventions. Derive relations from basic laws and state ideal-to-real regime limits. Identify experimental controls, and report `SD`, `SE`, or `CI` uncertainty honestly.
4. **Humanities / Historical / Conceptual:** Enforce strict **Non-STEM Isolation**. Never inject STEM equations, code exercises, or ML templates unless the topic uses quantitative methods. Organize around chronology, primary versus secondary evidence provenance, competing interpretations, and valid-versus-sound argument analysis.

### Companion Lab Eligibility and Overlays

Include [experimental-lab.md](../docs/formats/experimental-lab.md) only when the topic has genuine practical objectives (coding, calculation workshops, proof construction, circuits, simulations, or experiments). Omit labs automatically on conceptual humanities topics and keep analytical exercises in [mastery-pack.md](../docs/formats/mastery-pack.md).

Load [ece-circuits.md](../docs/overlays/ece-circuits.md) for circuits or electronics. Load [safety.md](../docs/overlays/safety.md) for cybersecurity, chemistry, biology, or physical apparatus topics.

## Examples

### Archetype Routing and Side-by-Side Mapping

| Topic | Archetype | Lab Eligible | Overlay |
|---|---|---|---|
| Integration by parts | Math | Yes (workshop) | None |
| C pointers | CS / Systems | Yes (code lab) | None |
| Op-amp amplifier | Science / Empirical | Yes (circuit lab) | [ece-circuits.md](../docs/overlays/ece-circuits.md) |
| Constitutional law | Humanities / Conceptual | No (omit lab) | None |

```python
# Equation: z = w^T x + b  ->  Code maps each term explicitly
z = sum(wi * xi for wi, xi in zip(w, x)) + b  # dot product plus bias b
```
