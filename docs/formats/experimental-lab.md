# Companion Experimental Lab Format

**When to load:** Load only when `experimental-lab` is eligible and included in the bundle plan. Omit labs automatically for conceptual humanities, `M3`, `M4`, `M6`, `M7`, `video_notes`, single-file requests, and `M5` guides. Omit labs under strict sources without practical tasks.

## Instructions

Create `<Topic> - Experimental Lab.md` alongside the main theory note. Link reciprocally to existing companions only. Follow [visuals.md](../../core/visuals.md) and [math_gates.md](../../core/math_gates.md).

### Discipline-Adaptive Lab Design

Match activities to practical objectives: coding walkthroughs, numerical workshops, proof workshops, circuit calculations, simulations, or defensive policy checks. Explain shared inputs and notation once in a short setup block, then focus tracks on what changes.

Restrict every construct, API, and operator to syntax taught visibly in the parent note or earlier in the lab. Explain every function's assumptions and input guards explicitly. Whenever instructing learners to run a script, include a complete runnable `main` or `if __name__ == "__main__":` driver.

Never end a lab with raw printed numbers alone. Add a `### What the Output Shows` domain-interpretation section after each run, plus 2 to 3 learner modification prompts with collapsed `> [!success]- Answer` blocks.

### Language Policy and Opt-In Rust

Default ML labs to **Python**. Include **Rust** only when requested explicitly. When Rust is requested, teach ownership, `&[f64]` slices, casts, and `Result`/`Option`. Verify crate APIs or mark `[UNVERIFIED]`, and compare conventions if paired with Python.

### Experiment Integrity and Verification

State in plain prose whether data are supplied, published, synthetic, or derived. State whether outputs are observed runs or predictions. Never emit internal `Origin:`, `Method:`, `Verification:`, or `/tmp` tags inside the saved note.

Run standalone code in `/tmp` when a safe runtime exists and report exact outputs only in chat. Otherwise mark unexecuted code `Static review only; not executed.`. Never fabricate readings or test outputs.

## Examples

### Lab Function, Interpretation, and Modification Prompt

````markdown
# Moving Average Filter — Experimental Lab

> [!info] Companion Navigation
> Parent: [[Moving Average Filter]] | Mastery: [[Moving Average Filter - Cheatsheet & Interview Q&A]]

**Scope:** Synthetic sensor signal; `moving_average` requires a non-empty list and positive window size `k`.

```python
def moving_average(values, k):
    if not values or k <= 0 or k > len(values):
        raise ValueError("Invalid signal or window size.")
    return [sum(values[i:i + k]) / k for i in range(len(values) - k + 1)]

if __name__ == "__main__":
    print(moving_average([2.0, 4.0, 6.0, 8.0], 2))
```

### What the Output Shows

The output `[3.0, 5.0, 7.0]` smooths adjacent pairs and shortens the series from 4 samples to 3.

**Try Modifying:** What happens when `k` equals `len(values)`?

> [!success]- Answer
> The function returns one value equal to the overall signal mean, `[5.0]`.
````
