# Quality Review, Semantic Gates, and Audit Contract

**When to load:** Load at Stage 6–7 of [runtime_pipeline.md](../../core/runtime_pipeline.md) or during `/scribe-audit`.

## Instructions

Run [validate_bundles.py](../../evaluations/validate_bundles.py) with [deny-rules.json](../../config/deny-rules.json) for all mechanical checks. These checks cover UTF-8, frontmatter, headings, fences, math delimiters, SVG/plugin bans, raster bytes, and wikilinks.

### Ten High-Signal Semantic Checks

Inspect the draft across these ten semantic dimensions:

1. **Beginner flow:** Read from line 1 to EOF with collapsed folds closed; confirm zero forward references.
2. **Prerequisites and symbols:** Confirm essential prerequisites and symbols appear visibly before first use.
3. **Math and code accuracy:** Verify derivations, bounds, rounding (`=` vs. `\approx`), and `/tmp` scratch runs (or `Static review only; not executed.`).
4. **Proof visibility:** Keep declared learning-objective proofs visible; put >10-line optional derivations in `> [!example]- Deep Dive: <Title>`.
5. **Archetype and CS gates:** Confirm Non-STEM isolation on humanities, and verify all **15 CS capability gates** on CS notes.
6. **Visual correspondence:** Match prose walkthroughs and printed observation checks against actual inspected images or valid `mermaid` labels.
7. **Misconceptions and practice:** Confirm 4-part error blocks and end-of-chapter problems that use fresh inputs.
8. **Source and safety:** Enforce `R-S0`–`R-I` permissions and [safety.md](../overlays/safety.md) limits.
9. **Companion acceptance (`COMP-001`):** Score labs and mastery packs independently (`>= 90/100` floor, zero critical defects); theory scores never accept companions.
10. **Post-save check:** Reopen saved files to confirm metadata, heading anchors, wikilinks, and honest 8-layer rendering disclosure.

### Hard Blockers and Bounded Repair

Block acceptance if any hard blocker remains. Hard blockers include factual errors, math errors, untaught constructs, hidden learning-objective proofs, Non-STEM leakage, unsafe steps, fabricated outputs, or deny-rule failures.

Apply at most **two bounded repair passes** targeting the earliest upstream defect and propagating fixes to companions. Resolve each artifact as `accepted`, `accepted_with_disclosed_limitations`, `repair_required`, or `blocked`.

### `/scribe-audit` Read-Only Contract

Inspect existing notes read-only across six profiles: **Factual**, **Pedagogical**, **Presentation**, **Scriptorium conformance**, **Bundle**, and **Currency**. Apply **Scriptorium conformance** only to native Scriptorium notes. Group findings by severity (`critical`, `major`, `moderate`, `minor`) and confidence (`confirmed`, `suspected`, `unverifiable`).

## Examples

### Structured `/scribe-audit` Finding

```yaml
finding:
  rule_id: "MATH-001"
  location: "Gradient Descent#Update Rule (line 48)"
  severity: "major"
  confidence: "confirmed"
  defect: "Worked trace uses step size eta = 0.1 without showing eta in the governing equation."
  correction: "Write w_new = w_old - eta * grad before the numerical trace."
```
