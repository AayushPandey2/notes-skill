# Companion Cheatsheet and Interview Pack

**When to load:** Load when generating `<Topic> - Cheatsheet & Interview Q&A.md` for an `M1` or `M2` bundle. Skip for single-file requests or strict sources without practice permission.

## Instructions

Open with matching YAML frontmatter, `# <Topic> — Cheatsheet & Interview Q&A`, and symmetric `Companion Navigation` linking verified files. Keep every method, fact, mechanism, API, symbol, and primary-source section citation strictly inside parent-chapter scope. Verify every technical term, doctrine, and section reference in every question and answer appears in the parent chapter; remove any untaught concept before saving.

### High-Yield Scannable Cheat Sheet

1. Organize by **tasks and decisions**, never by copied prose paragraphs from the main note.
2. Build compact `<= 3`-column tables (`Task / Pattern | Formula, Syntax, or Rule | Validity Condition / Trap`).
3. Place standalone key formulas in `\boxed{...}` (one per `$$` block, operators outside) with explicit units and assumptions. For iterative freeze-and-redistribute algorithms, write the explicit multi-pass condition or restrict closed-form ratios strictly to unfrozen tracks.
4. Add a concise `> [!warning] High-Frequency Traps` callout listing `Trap -> True Rule` bullets.

### Topic-Adaptive Question Bank (15+ Distinct Questions)

Write **at least 15 distinct questions** (scale higher for broad or multi-chapter topics). Never repeat inline examples, *Pause & Predict* prompts, or worked ladder fixtures, never reuse identical scenarios or dollar amounts across questions, and never pad with paraphrases. Omit empty difficulty tiers and compute ranges from actual IDs.

Match the theory-to-practical ratio to the topic's real demand:

- **High-practical** (procedural Math, DSA/coding, applied ML, circuits, systems): **70%–80% practical** (calculations, code, tracing, debugging, edge cases) and **20%–30% theory**.
- **Hybrid** (Physics, ML theory, OS, networking, statistics): **~50% practical** and **~50% theory**.
- **High-theory / conceptual** (proof-based Math, Humanities, Philosophy, History, Law): **70%–80% theory/analytical** and **20%–30% applied case analysis**.

Cover every subtopic, regime, and case by mixing diverse question types:

- **Conceptual / Mechanism:** Explain *why* a law or rule holds and what breaks when assumptions drop.
- **Disguised Method Selection:** Omit the method name so learners identify the right technique first.
- **Edge-Case and Boundary Traps:** Test zero, negative, empty, singular, tie, saturation, or non-ideal extremes.
- **Diagnosis / Spot-the-Bug:** Present a flawed derivation or broken snippet and ask for the root cause and fix.
- **Perturbation / What-If:** Ask how outputs change when a key parameter or constraint shifts.
- **Comparison and Trade-Off:** Contrast two competing methods and state the exact condition that flips the choice.
- **Full Applied / Exam Problems:** Write multi-step numerical, derivation, coding, or scenario problems across all major cases.

### Full Exam-Style Answers

Place every answer inside a top-level `> [!success]- Answer` fold and quote EVERY interior line (blank lines, code fences, `stdout`, `**Code Breakdown:**` notes, and `$$` lines) with `>`. Keep all expected `stdout` and breakdowns inside the fold so zero answers or spoiler titles leak outside. Write full exam-grade solutions without draft `?` or `Wait:` markers:

- *Numerical / Math:* Givens -> Governing formula & conditions -> Vertical `aligned` steps -> `\boxed{...}` result with units -> Independent sanity check.
- *Code / CS:* Approach -> Self-contained guarded runnable code (`bool`, `isfinite`, bounds; zero untaught Lab-only helpers) -> Exact execution trace, verbatim `stdout` from that shown snippet, and `**Code Breakdown:**` -> Complexity & edge cases.
- *Theory / Humanities:* Clear thesis -> Causal mechanism or primary evidence -> Concrete example/counterexample -> Scope limit or objection.

Verify every numerical answer and runnable script in `/tmp` before saving, and emit zero `/tmp` references in saved notes.

## Examples

### Scannable Cheat Sheet and Exam Answer

```markdown
| Task / Pattern | Formula or Rule | Validity Condition / Trap |
|---|---|---|
| Count roots of $ax^2+bx+c=0$ | $\Delta = b^2 - 4ac$ | Check $a \neq 0$ before assuming quadratic |

> [!warning] High-Frequency Traps
> - Dropping $a \neq 0$ -> Check linear case $bx + c = 0$ when $a = 0$.

**Q1. Find every real $k$ so $x^2 - kx + 9 = 0$ has one distinct real root.**

> [!success]- Answer
> **Givens:** Quadratic $x^2 - kx + 9 = 0$ with $a = 1$, $b = -k$, and $c = 9$.
>
> **Formula:** One repeated root requires discriminant $\Delta = b^2 - 4ac = 0$ with $a \neq 0$.
>
> $$
> \begin{aligned}
> (-k)^2 - 4(1)(9) &= 0 \\
> k^2 &= 36 \\
> k &= \boxed{\pm 6}
> \end{aligned}
> $$
>
> **Check:** Substituting $k = 6$ gives $(x - 3)^2 = 0$; $k = -6$ gives $(x + 3)^2 = 0$.
```
