# Companion Experimental Lab Format

**When to load:** Load only when `experimental-lab` is eligible and included in the bundle plan. Omit labs automatically for conceptual humanities, history, philosophy, `M3`, `M4`, `M6`, `M7`, `video_notes`, single-file requests, and `M5` guides.

## Instructions

Generate `<Topic> - Experimental Lab.md` **only** when the topic requires practical coding, numerical solving, simulation, circuit or physical modeling, or proof construction. Emit zero links to omitted labs. Follow [visuals.md](../../core/visuals.md) and [math_gates.md](../../core/math_gates.md).

### Required High-Value Lab Structure

Include these six sections in order when a lab is eligible:

1. **Setup and Prerequisite Lock:** State exact language, tool versions, and dependencies. Restrict every construct to taught syntax and keep deferred-guard claims synced with code.
2. **Predict-Before-Run Hypothesis:** Ask the learner to predict the output before running. Verify every number in the prediction answer by executing the formula.
3. **Complete Runnable Implementation:** Document parameter bounds on every Lab class and helper, qualifying checks deferred to challenges. Include validation, edge guards, a `main` driver, and verified `stdout`.
4. **Controlled Parameter or Ablation Table:** Vary one parameter or condition at a time while holding others fixed. Record exact numerical changes in a compact table.
5. **Break It on Purpose:** Show one standalone buggy snippet and one standalone fixed snippet (runnable individually without `NameError`), with observed `stdout` below both.
6. **What the Output Shows and Challenges:** Interpret domain meaning after each run. Close with 2 to 3 challenges (`> [!hint]-` and `> [!success]-`), verifying each edit inside the full Section 3 script with its RNG state.

### Language Policy and Integrity

Default ML labs to **Python**. Include **Rust** only when requested explicitly, teaching ownership, `&[f64]` slices, casts, and `Result`/`Option`.

State in plain prose whether data are supplied, published, synthetic, or derived. Never emit `Origin:`, `Method:`, `Verification:`, or `/tmp` tags inside the saved note. Execute standalone code in `/tmp` when safe runtimes exist and report exact outputs only in chat; otherwise label code `Static review only; not executed.`.

## Examples

### Lab Debugging, Interpretation, and Challenge

````markdown
# Moving Average Filter — Experimental Lab

> [!info] Companion Navigation
> Parent: [[Moving Average Filter]] | Mastery: [[Moving Average Filter - Cheatsheet & Interview Q&A]]

**Setup:** Python 3.12 (`moving_average` requires a non-empty float list and integer `1 <= k <= len(values)`).

**Predict First:** Will increasing `k` widen or shrink the output list for `[2.0, 4.0, 6.0, 8.0]`?

```python
def moving_average(values, k):
    if not values or k <= 0 or k > len(values):
        raise ValueError("Invalid signal or window size.")
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]

if __name__ == "__main__":
    print(moving_average([2.0, 4.0, 6.0, 8.0], 2))
```

Expected `stdout`: `[3.0, 5.0, 7.0]`.

### What the Output Shows

Averaging adjacent pairs smooths step jumps and shortens the 4-sample input to 3 windows.

**Challenge 1:** What does `moving_average([2.0, 4.0, 6.0, 8.0], 4)` return?

> [!hint]- Hint
> Count how many windows fit when `k` equals `len(values)`.

> [!success]- Answer
> It returns `[5.0]`, a single value equal to the signal mean.
````
