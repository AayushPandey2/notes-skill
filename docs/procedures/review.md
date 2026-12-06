# Quality Review and Semantic Gates

**When to load:** Load at Stage 6–7 of [runtime_pipeline.md](../../core/runtime_pipeline.md).

## Instructions

Run [validate_bundles.py](../../evaluations/validate_bundles.py) with [deny-rules.json](../../config/deny-rules.json) for mechanical checks. These checks cover UTF-8, frontmatter, headings, fences, math delimiters, SVG/plugin bans, `/tmp` leaks, raster bytes, and wikilinks.

### Ten High-Signal Semantic Checks

Inspect the draft across these ten semantic checks:

1. **Interleaved flow and fulfillment:** Confirm an early Mental Model and concrete example precede heavy optimization or calculus, and upgrades follow motivating failures. Teach every Learning Objective and heading term inside its section.
2. **Zero undefined jargon or symbols:** Define every term and symbol before first use, including in early intuition, Prerequisites, tables, and Deep Dive folds. Extract all symbols into `## Notation Reference`.
3. **Boxed math, conventions, and scope:** Verify one-formula-per-line `\boxed{...}` math, uniform counting conventions across tables and companions, and library scaling. Confirm every *"raise/lower"* or *"increase/decrease"* verb matches the inequality (`new > old` means raise). Include multi-sample ($n > 1$) coverage where relevant.
4. **Proof visibility and title parity:** Keep declared learning-objective proofs visible. Place optional >10-line derivations in `> [!example]- Deep Dive: <Title>`, matching each title to the exact principle proved inside.
5. **Code parity and 15 CS gates:** Confirm Non-STEM isolation, domain pillars, and all **15 CS capability gates**. Verify every promised test runs in `__main__` with `stdout`, mutation loops share termination guards, and all helpers state valid float bounds in docstrings.
6. **Visual scope and alignment:** Confirm 2 to 7 visuals pairing verified rasters and chronological Mermaids. Check disk paths, aligned axis notation, and zero multi-class or advanced images in binary or intro sections.
7. **Universal answer and LO coverage:** Confirm every checkpoint, *Pause & Predict*, figure prompt, and `## Practice Exercises` item has `> [!success]- Answer`. Confirm every Learning Objective maps 1-to-1 to at least one Practice Exercise.
8. **Depth, bridges, and clean output:** Confirm full late-section depth, 4-part error blocks, smooth section bridges, and zero `/tmp` or rubric leaks.
9. **Source, safety, and companions:** Enforce `R-S0`–`R-I` bounds and [safety.md](../overlays/safety.md) limits. Score companions under `COMP-001` (`>= 90/100`, zero dead links).
10. **Post-save verification:** Reopen saved files to verify metadata, anchors, and wikilinks. Report execution and rendering status in chat.

### Hard Blockers and Bounded Repair

Block acceptance if any hard blocker remains. Hard blockers are factual errors, math errors, untaught syntax, hidden proofs, Non-STEM leakage, unsafe steps, fabricated outputs, or deny-rule failures.

Apply at most **two bounded repair passes** targeting the earliest upstream defect and propagating fixes to companions. Resolve each artifact as `accepted`, `accepted_with_disclosed_limitations`, `repair_required`, or `blocked`.

## Examples

### Structured Review Finding

```yaml
finding:
  rule_id: "MATH-001"
  location: "Gradient Descent#Update Rule (line 48)"
  severity: "major"
  confidence: "confirmed"
  defect: "Worked trace uses step size eta = 0.1 without showing eta in the governing equation."
  correction: "Write w_new = w_old - eta * grad before the numerical trace."
```
