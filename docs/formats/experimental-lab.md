# Companion Experimental Lab Format

**When to load:** Load ONLY when the user explicitly requests an experimental lab or hands-on practical. Never generate automatically; emit zero dead links when omitted.

## Instructions

Build practical intuition so learners apply the topic independently to build real systems or solve real exam and engineering problems. Generate `<Topic> - Experimental Lab.md` ONLY on explicit user request (`explicit_request_only`). Omit it automatically on all other requests and emit zero links to omitted labs. Follow [visuals.md](../../core/visuals.md) and [math_gates.md](../../core/math_gates.md).

### One Implementation Stack Lock

Emit strictly ONE primary implementation stack per lab. If the prompt names a language or library (such as PyTorch, Rust, or Java), use ONLY that stack. Never add the default stack alongside a requested stack.

When the prompt leaves the stack unspecified, apply these domain defaults:

- **ML / Data Science:** Use `scikit-learn` with `NumPy` and `pandas` (`PyTorch` for Deep Learning).
- **Frontend / Backend:** Use the leading modern library or framework for that topic.
- **CS — DSA:** Use modern C++ (`C++17` or `C++20`).
- **CS — Systems:** Use the standard systems language for that topic (such as `C11` for OS or memory).
- **ECE / EEE:** Use analytical problem solving with zero code by default. Use C, Embedded C, or HDL ONLY when that topic requires code.
- **Mathematics, Physics, and Pure Analytical Subjects:** Use ZERO Python or coding. Never add code where coding is unnecessary.

### Blueprint A: Code and Engineering Lab

Use Blueprint A for ML, CS, Frontend, Backend, and code-dependent ECE topics:

1. **Setup, Predict, and Idiomatic Implementation:** Open with an explicit `Setup` note naming runtime version, module mode or file extension, and exact CLI command, plus a brief **Predict Before Running** question with a collapsed answer fold. Present the complete runnable program (matching any saved companion script verbatim byte-for-byte) with contract docstrings, input guards, parameter bounds, verified `stdout`, and a concise **What the Output Shows** synthesis.
2. **Collapsed Line-by-Line Breakdown:** Place `> [!example]- Code Breakdown: <Concise Title>` below every unfolded code block, explaining each line, function, and parameter choice. Keep solution code, `stdout`, and `**Code Breakdown:**` notes inside `> [!success]- Solution` so no answers or spoilers leak outside.
3. **When to Use Which Variant (Diff-Only Blocks):** Compare alternative solvers, methods, or configurations in prose and one `<= 3`-column controlled comparison table (`Variant | Changed Parameter | Measured Effect`). Show ONLY the small changed block; never re-paste the full core engine.
4. **Debugging Clinic and Practical Challenges:** Show 1 to 2 realistic broken standalone variants (`wrong output -> root cause -> fixed snippet`). Close with graduated challenges on distinct fixtures, keeping each solution's code, `stdout`, and `**Code Breakdown:**` inside `> [!success]- Solution` (reusing shared helpers and testing every specified source state or edge branch).

### Blueprint B: Analytical Problem-Solving Lab

Use Blueprint B with ZERO code for Mathematics, Physics, and analytical ECE/EEE topics:

1. **"Inside Your Head" Exam Approach:** List the exact mental steps to read a question, spot the pattern, and check every boundary case before solving.
2. **Multiple Detailed Practical Solutions:** Solve distinct problem types step by step using vertical `aligned` derivations, `\boxed{...}` final answers, unit checks, and common trap warnings.

### Language Integrity and Verification

State in plain prose whether data are supplied, published, synthetic, or derived. Never write `Origin:`, `Method:`, `Verification:`, or `/tmp` inside saved notes. Execute standalone code in `/tmp` when safe runtimes exist and report `stdout` in chat; otherwise mark `Static review only; not executed.`.

## Examples

### Blueprint A Compact Layout

````markdown
```python
from sklearn.linear_model import LogisticRegression
model = LogisticRegression(C=1.0, max_iter=200).fit(X_train, y_train)
print(round(model.score(X_test, y_test), 4))
```

> [!example]- Code Breakdown: Logistic Regression Fit
> `C=1.0` sets moderate inverse L2 strength; we skip raw gradient loops because `lbfgs` converges faster cleanly.

Swap only the solver option to test stochastic updates on large tables:

```python
model = LogisticRegression(solver="saga", penalty="l1", C=1.0, max_iter=500).fit(X_train, y_train)
```

> [!example]- Code Breakdown: SAGA Sparse Solver Diff
> Switching `solver="saga"` enables `penalty="l1"` sparse feature selection on large datasets without rewriting the pipeline.

> [!success]- Solution
> Standardize features inside `make_pipeline(StandardScaler(), ...)` so penalty shrinkage stays balanced across columns.
````
