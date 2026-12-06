# Teaching Core and Theory Quality

**When to load:** Load for substantive learning notes (`M1`, `M2`, `M4`, `M5`, `M7`, and video notes). Skip for compact `M3` cheat sheets unless deep theory is requested.

## Instructions

### Self-Contained Scope and Prerequisites

Make every main theory note self-contained for its declared baseline. Never hide essential concepts, syntax, or prerequisites inside companion labs, cheat sheets, or collapsed folds.

Apply this three-tier prerequisite policy:

| Tier | Rule |
|---|---|
| **Essential** | Teach visibly with intuition and a small example before use |
| **Supporting** | Give a brief inline bridge or `> [!note]- Prerequisite` block |
| **Extended** | Link to another note or omit from the main flow |

Never bypass an untaught rule with `"Recall that..."`.

### Progressive Explanation and Maturity

Introduce the concept before naming the technical term. Teach simpler baselines before upgrades, showing the exact failure that motivates the upgrade.

Develop core ideas to the target level on the 0–5 maturity scale:

1. **Recognition (`1`):** Names and situates the idea.
2. **Explanation (`2`):** Gives definition, plain meaning, example, and boundary.
3. **Mechanism (`3`):** Explains how and why each step changes state.
4. **Analytical (`4`):** States invariants, assumptions, ideal-to-real limits, and failures.
5. **Transfer (`5`):** Applies to unseen cases and diagnoses failures in reverse.

When teaching an idealized model, state the ideal assumptions, relax them explicitly, and note the added complexity. Distinguish definitions, theorems, empirical laws, approximations, conventions, and interpretations cleanly.

### Active Recall and Mental Model Closing

Place `### Concept Checkpoint` prompts right after major turning points. Pair each visible prompt with separate `> [!hint]- Hint` and `> [!success]- Solution` callouts.

Include brief recognition cues (`If you see X -> use Y`) to support spaced and interleaved recall. End substantive notes with a concise `## Mental Model` section built as a workflow diagram or compact table. Never introduce new concepts in the closing summary.

## Examples

### Distributed Checkpoint

```markdown
### Concept Checkpoint — Threshold Boundary

Predict the perceptron output when $\mathbf{w}^\top \mathbf{x} + b = 0$ under the convention $\hat{y} = \operatorname{sgn}(z)$ with update on $y_i z \le 0$.

> [!hint]- Hint
> Check whether zero triggers the update condition.

> [!success]- Solution
> At $z = 0$, the condition $y_i z \le 0$ holds for any $y_i$, so the rule triggers a weight update.
```

### Compact Mental Model Table

```markdown
## Mental Model

| Question | Decision Rule | Key Boundary |
|---|---|---|
| Binary probability | Logistic regression | Assumes log-odds linearity |
| Hard class margin | Linear SVM | Sensitive to margin outliers |
```
