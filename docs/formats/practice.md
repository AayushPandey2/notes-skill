# Practice and Assessment Format

**When to load:** Load for `M4` worked solutions and `M6` static assessments, flashcards, or mock exams. Never load for interactive `/scribe-quiz` chat sessions.

## Instructions

Emit a single artifact saved in `<Topic>/` when part of a topic bundle, or `Practice Sets/` when requested standalone. Keep notation and assumptions identical to sibling notes.

### Worked Solutions (`M4`)

Select the solution mode matching the discipline: Calculation, Proof construction, Algorithm tracing, Diagnosis, Design, or Evidence interpretation. For design, diagnosis, or interpretation tasks, state whether a solution is valid or unique.

Omit the Table of Contents for narrow sets of 1 to 3 problems on one method. Include a `Pattern | Method | Precondition` recognition table when a set mixes methods.

Under `### Problem <k>: <Title>`, state constraints, select the method, show every step visibly, give the result, and check it. On multi-problem sets, fade guidance from full steps to collapsed hints and solutions.

### Static Assessments, Flashcards, and Mock Exams (`M6`)

Sample across recall, explanation, execution, prediction, diagnosis, and transfer. Scale item count to topic breadth (`10–14` narrow, `15–20` full) and compute tier heading ranges (`Q1–Q<n>`) from actual item IDs.

For misconception-sensitive MCQs, tie each wrong option to a specific false belief. Put hints in `> [!hint]- Hint` and full answers in `> [!success]- Solution`, quoting every interior line with `>`.

## Examples

### Faded Assessment Question

```markdown
### Q1. Single Distinct Root

Find every real $k$ for which $x^2 - kx + 9 = 0$ has exactly one distinct real root.

> [!hint]- Hint
> Check when the quadratic discriminant equals zero.

> [!success]- Solution
> Set $\Delta = (-k)^2 - 4(1)(9) = 0$, so $k^2 = 36$ and $k = \pm 6$.
>
> **Check:** $k = 6$ gives $(x - 3)^2 = 0$, and $k = -6$ gives $(x + 3)^2 = 0$. Dropping $-6$ misses a valid root.
```
