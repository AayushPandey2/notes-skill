# Quality Review and Semantic Gates

**When to load:** Load at Stage 6–7 of [runtime_pipeline.md](../../core/runtime_pipeline.md).

## Instructions

Run [validate_bundles.py](../../evaluations/validate_bundles.py) with [deny-rules.json](../../config/deny-rules.json) for mechanical checks. These checks cover UTF-8, frontmatter, headings, fences, math delimiters, SVG/plugin bans, `/tmp` leaks, raster bytes, and wikilinks.

### Ten High-Signal Semantic Checks

Inspect the draft across these ten semantic checks:

1. **Interleaved flow and fulfillment:** Confirm an early Mental Model and concrete example precede heavy optimization or calculus, and upgrades follow motivating failures. Teach every Learning Objective and heading term inside its section, and deliver every forward transition promise.
2. **Zero undefined jargon or symbols:** Expand acronyms and define every term, signal, numeral rule, and symbol before first use. Extract all scalars, subscripted symbols, index variables, taught core APIs or properties, and bolded concepts, foreign terms, or named principles across all notes into `## Notation Reference` or the glossary, bridge scalar-to-matrix jumps, and reject untaught methods, doctrines, or primary-source citations in companion packs.
3. **Boxed math, conventions, and scope:** Verify one-formula-per-line `\boxed{...}` math with zero `&` or `\\` tokens inside `\boxed{...}`, asymptotic $O(\cdot)$ scaling, uniform counting conventions, unit divisors (`1024` vs `1000`), and library scaling. Verify every intermediate derivation line, rate or scale multiplier ratio, worked trace vs. closed-form match (never compress iterative freeze-and-redistribute algorithms into false one-pass `max(floor, ratio)` formulas), inline/callout number, and small-perturbation limit. Confirm *"raise/lower"* verbs and paired sign arguments agree. Include multi-sample ($n > 1$) coverage.
4. **Proof visibility and title parity:** Keep declared learning-objective proofs visible. Place optional >10-line derivations in `> [!example]- Deep Dive: <Title>`, matching each title to the exact principle proved inside.
5. **Code parity and 15 CS gates:** Confirm Non-STEM isolation, domain pillars, official-doc idioms, stdlib-to-library bridges, contract docstrings with explicit parameter bounds on all Main Note and Lab functions/classes, symmetric boundary guards, documented structural preconditions, and all **15 CS capability gates**. Execute Main Note code and exercises strictly against Main Note definitions alone—never an extended lab module. Require every runnable exercise and Q&A snippet to be self-contained (zero Lab-only helpers) and reproduce printed `stdout` verbatim from the shown code. Confirm chapter code matches saved helper files verbatim and implements every promised prose invariant. Confirm every unfolded programming block carries `> [!example]- Code Breakdown: <Title>` beneath it, and every answer-fold code block keeps its `stdout` and `**Code Breakdown:**` inside `> [!success]- Answer` or `Solution`. When a lab is requested, enforce ONE stack, explicit `Setup`, **Predict Before Running**, post-output synthesis, diff-only or shared-helper edits, and zero unnecessary code in Math or Physics.
6. **Visual scope and alignment:** Confirm visuals scale to topic need (`7 to 12+` in visually rich chapters; none forced in pure symbolic math), and verify every image teaches a distinct new aspect. Check disk paths, aligned notation, inline symbol bridges, normalized diagnostic branches, edge colors, region intersections, curves, and top-level 3-part Pause-and-Predict framing.
7. **Universal answer and LO coverage:** Confirm every visible checkpoint, *Pause & Predict*, figure prompt, and `## Practice Exercises` item has a top-level sibling `> [!success]- Answer` (never nested `> > [!`). Verify every prompt-referenced snippet is visibly present, exercise numbers match between prompts and `stdout`, and `## Practice Exercises` explicitly tests every named mechanism, verb, and sub-clause inside each mapped Learning Objective.
8. **Depth, tone, and clean output:** Confirm full late-section depth, 4-part error blocks, smooth section bridges, and zero `/tmp` or draft scratchpad (`Wait:`, `?` trial guesses) leaks. Reject raw `$` math in headings or callout title lines (`> [!type] Title`), currency `$`/`\$` collisions with LaTeX math (require `USD ...`), filler shortcuts (`"simply"`, `"trivially"`, `"obviously"`), comparison tables over three columns, and untaught summary claims or disguised transforms.
9. **Source, safety, and companions:** Enforce `R-S0`–`R-I` bounds, docs-first CS/ML sourcing, and [safety.md](../overlays/safety.md) limits. Generate [experimental-lab.md](../formats/experimental-lab.md) ONLY on explicit request (`explicit_request_only`, zero dead links when omitted). Verify Mastery Packs enforce strict parent-chapter term and API parity across every question and answer, include `>= 15` distinct non-duplicated questions (unique numerical fixtures) across all 7 types, match topic theory-to-practical ratios, keep chronology and parent closure, use `>`-quoted `> [!success]- Answer` exam folds, and reach `COMP-001` (`>= 90/100`).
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
