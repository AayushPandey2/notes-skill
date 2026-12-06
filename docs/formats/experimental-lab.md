# Companion Experimental Lab Format

**When to load:** Load only when `experimental-lab` is eligible and included in the bundle plan. Omit labs automatically for conceptual humanities, `M3`, `M4`, `M6`, `M7`, `/scribe-ytnotes`, single-file requests, and `M5` guides. Omit labs under strict sources without practical tasks.

## Instructions

Create `<Topic> - Experimental Lab.md` alongside the main theory note. Link reciprocally to existing companions only. Follow [visuals.md](../../core/visuals.md) and [math_gates.md](../../core/math_gates.md).

### Discipline-Adaptive Lab Design

Match activities to practical objectives: coding walkthroughs, numerical workshops, proof workshops, circuit calculations, simulations, or defensive security policy checks. Explain shared inputs and notation once in a short setup block, then focus tracks on what changes.

Restrict every construct, API, and operator to syntax taught visibly in the parent note or earlier in the lab. Never introduce untaught syntax inside collapsed folds. Whenever instructing learners to run a script, include a complete runnable `main` or `if __name__ == "__main__":` driver.

### Language Policy and Opt-In Rust

Default Machine Learning labs to **Python**. Include **Rust** only when the user explicitly requests Rust. Never add Rust for performance, production, or completeness wording alone.

When Rust is explicitly requested, teach ownership, slices (`&[f64]`), numeric casts, and `Result`/`Option` error handling. Verify crate APIs when permitted or mark `[UNVERIFIED]`, and compare conventions if paired with Python.

### Experiment Integrity and Verification

Distinguish three experiment attributes in prose: **Origin**, **Method**, and **Verification**. Use `user-supplied`, `published`, `synthetic`, or `author-derived` for **Origin**. Use `analytical`, `manual_arithmetic`, `simulation`, `measurement`, or `execution` for **Method**. Use `independently_checked`, `statically_reviewed`, or `unverified` for **Verification**.

When a safe runtime exists, execute standalone code in `/tmp` and record the exact toolchain and observed `stdout`/`stderr`. Otherwise close code sections with `Static review only; not executed.`. Never fabricate apparatus readings or test outputs.

## Examples

### Lab Header and Verified Scratch Output

````markdown
# Logistic Thresholding — Experimental Lab

> [!info] Companion Navigation
> Parent: [[Logistic Thresholding]] | Mastery: [[Logistic Thresholding - Cheatsheet & Interview Q&A]]

**Scope:** Synthetic 1D threshold trace (`Origin: synthetic`, `Method: execution`, `Verification: statically_reviewed`). Verified with `python3` in `/tmp`.

```python
def predict(scores, threshold=0.5):
    return [1 if s >= threshold else 0 for s in scores]

if __name__ == "__main__":
    print(predict([0.2, 0.5, 0.8]))
```

Observed `stdout`: `[0, 1, 1]`.
````
