# Companion Cheatsheet and Interview Pack

**When to load:** Load when generating `<Topic> - Cheatsheet & Interview Q&A.md` for an `M1` or `M2` bundle. Skip for single-file requests or strict sources without practice permission.

## Instructions

Open with matching YAML frontmatter, `# <Topic> — Cheatsheet & Interview Q&A`, and a navigation callout linking only verified companions. Keep every method, derivative, historical fact, causal mechanism, comparison, and symbol strictly inside parent-chapter scope. Cross-check every Q&A, scope limit, and challenge term against the parent chapter so zero untaught mechanisms appear. Use fresh inputs, cases, and scenarios in every problem. Never copy worked examples or end-of-chapter exercise theses from the chapter or lab. Never introduce untaught syntax.

Include three focused sections:

1. **Reference Sheet:** Build compact tables (`<= 3` columns for prose, `<= 5` columns for compact symbols) by learner task or domain law. Add short recognition cues (`If asked X -> use Y`) and high-yield traps.
2. **Minimum 15 Adaptive Q&A and Applied Items:** Write **at least 15 distinct questions** split across theory and practice. Match the theory-to-practice ratio to the subject. Use ~30% theory / 70% practice for Math or CS, ~50/50 for Physics or ECE, and ~70/30 for Humanities. Include at least two distinct applied problems per covered chapter. Omit empty difficulty tiers and compute ranges from actual IDs.
3. **Full Exam-Style Model Answers:** Put every answer inside a collapsed `> [!success]- Answer` fold with every interior line prefixed by `>`. Match depth to question type:
   - *Numerical / Math:* Givens -> Formula & conditions -> Vertical `aligned` steps -> `\boxed{...}` final value with units -> Sanity check.
   - *Code / CS:* Approach -> Complete guarded code (`bool`, `isfinite`, bounds) -> Execution trace & `stdout` -> Complexity & edge cases.
   - *Theory / Humanities:* Clear thesis -> Causal mechanism or primary evidence -> Concrete example or counterexample -> Scope limit or objection.

## Examples

### Collapsed Exam-Style Answer

```markdown
**Q1. Find every real $k$ so $x^2 - kx + 9 = 0$ has one distinct real root.**

> [!success]- Answer
> **Givens:** Quadratic $x^2 - kx + 9 = 0$ with $a = 1$, $b = -k$, and $c = 9$.
>
> **Formula:** One repeated real root occurs when discriminant $\Delta = b^2 - 4ac = 0$.
>
> $$
> \begin{aligned}
> (-k)^2 - 4(1)(9) &= 0 \\
> k^2 &= 36 \\
> \boxed{k = \pm 6}
> \end{aligned}
> $$
>
> **Check:** Substituting $k = 6$ gives $(x - 3)^2 = 0$, and $k = -6$ gives $(x + 3)^2 = 0$.
```
