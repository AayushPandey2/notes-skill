# Quality Review and Semantic Gates

**When to load:** Load at Stage 6–7 of [runtime_pipeline.md](../../core/runtime_pipeline.md).

## Instructions

Run [validate_bundles.py](../../evaluations/validate_bundles.py) with [deny-rules.json](../../config/deny-rules.json) for mechanical checks. These checks cover UTF-8, frontmatter, headings, fences, math delimiters, SVG/plugin bans, `/tmp` leaks, raster bytes, and wikilinks.

### Ten High-Signal Semantic Checks

Inspect the draft across these ten semantic checks:

1. **Interleaved flow and fulfillment:** Confirm an early Mental Model and concrete example precede heavy optimization or calculus, and upgrades follow motivating failures. Teach every Learning Objective and heading term inside its section, and deliver every forward transition promise.
2. **Zero undefined jargon or symbols:** Expand acronyms and define every term, signal, numeral rule, and symbol before first use. Extract all scalars and subscripted symbols into `## Notation Reference`, bridge scalar-to-matrix jumps, and reject untaught methods or contrasts in companion packs.
3. **Boxed math, conventions, and scope:** Verify one-formula-per-line `\boxed{...}` math, asymptotic $O(\cdot)$ scaling, uniform counting conventions, unit divisors (`1024` vs `1000`), and library scaling. Verify every intermediate derivation line, iterative-vs-closed-form boundary threshold, inline/callout number, and small-perturbation limit. Confirm *"raise/lower"* verbs and paired sign arguments agree. Include multi-sample ($n > 1$) coverage.
4. **Proof visibility and title parity:** Keep declared learning-objective proofs visible. Place optional >10-line derivations in `> [!example]- Deep Dive: <Title>`, matching each title to the exact principle proved inside.
5. **Code parity and 15 CS gates:** Confirm Non-STEM isolation, domain pillars, and all **15 CS capability gates**. Execute each fenced snippet standalone without `NameError`, verify `stdout` and print-label parity, and match `Bounds:`/`Returns:` docstrings and uniform guards across chapter, Lab, and Q&A helpers.
6. **Visual scope and alignment:** Confirm 2 to 7 visuals pairing verified rasters and compact Mermaids (`<= 700px` wide). Check disk paths, aligned axis notation, inline symbol-variant bridges, normalized diagnostic branches, and zero multi-class images in intro sections. Verify individual edge colors, region intersections, arrows, profiler spans, curves, mutually exclusive diamonds, and prose counts match saved visuals. Confirm pipeline Mermaids match code guards and carry top-level 3-part Pause-and-Predict framing.
7. **Universal answer and LO coverage:** Confirm every visible checkpoint, *Pause & Predict*, figure prompt, and `## Practice Exercises` item has a top-level sibling `> [!success]- Answer` (never nested `> > [!`). Verify each exercise tests the exact action verb and task of its mapped Learning Objective.
8. **Depth, tone, and clean output:** Confirm full late-section depth, 4-part error blocks, smooth section bridges, and zero `/tmp` leaks. Reject currency `$`/`\$` collisions with LaTeX math (require `USD ...`), filler shortcuts (`"simply"`, `"trivially"`, `"obviously"`), comparison tables over three columns, and untaught summary claims.
9. **Source, safety, and companions:** Enforce `R-S0`–`R-I` bounds and [safety.md](../overlays/safety.md) limits. Verify biographical chronology, label hypothetical prompts honestly, and deduplicate companion exercises against chapter problems. Score companions under `COMP-001` (`>= 90/100`, zero dead links).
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
