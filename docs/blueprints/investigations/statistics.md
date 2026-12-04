# Statistics & Probability Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md).

## Applicability & Shared Sample Dataset
Applies to probability models, estimation, confidence intervals, hypothesis tests, and causal inference. Define population parameter vs. sample estimator, distributional/independence assumptions, and one shared small dataset once.

## Practical Realizations
1. **Manual Calculation:** Hand-compute probabilities, estimators, test statistics, or intervals on the shared sample dataset.
2. **Formal Reasoning:** Derive or justify the governing estimator/test statistic and its null/sampling-distribution assumptions.
3. **Simulation or Data Analysis:** Use a Python or R example to explain repeated sampling (scratch-verified when a safe local runtime is available; otherwise label predicted output as a prediction and apply shared lab evidence rules).
4. **Assumption, Significance Verification & Independent Practice:** Check sensitivity to outliers, dependence, or small $n$, separate **statistical vs. practical significance** (noting simulation illustrates sampling rather than proving a theorem), and conclude with coverage-driven **Independent Analysis Prompts** (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
Honor Python or R as appropriate without unsolicited languages, verify $p$-value wording (test-statistic extremeness under $H_0$), record `code_execution: verified_scratch` when standalone simulation code ran in an external scratch directory, and otherwise end with **`Source and static review only; not compiled or executed here.`** (or **`Hand-calculated and analytical review only (no code executed).`** when no code appears).

## Statistical Question-Family Workshops
Select estimation, testing, probability, design, diagnostics or modeling families by topic; datasets and code are optional. Teach recognition, estimand/null and alternative, assumptions, method selection, complete calculations, effect/uncertainty interpretation and conclusion in context. Compare valid methods, boundary cases, multiplicity or confounding when relevant, and characteristic interpretation errors. Independently check arithmetic or a known limiting case without presenting synthetic data as empirical evidence.
