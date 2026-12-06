# Quality Review and Semantic Gates

**When to load:** Load at Stage 6–7 of [runtime_pipeline.md](../../core/runtime_pipeline.md).

## Instructions

Run [validate_bundles.py](../../evaluations/validate_bundles.py) with [deny-rules.json](../../config/deny-rules.json) for all mechanical checks. These checks cover UTF-8, frontmatter, headings, fences, math delimiters, SVG/plugin bans, raster bytes, and wikilinks.

### Twelve High-Signal Semantic Checks

Inspect the draft across these twelve semantic checks:

1. **Beginner flow:** Read from line 1 to EOF with collapsed folds closed; confirm zero forward references.
2. **Prerequisites and symbols:** Confirm essential prerequisites and symbols appear visibly before first use.
3. **Math and code accuracy:** Verify derivations, bounds, rounding (`=` vs. `\approx`), and `/tmp` scratch runs (or `Static review only; not executed.`).
4. **Proof visibility:** Keep declared learning-objective proofs visible; put >10-line optional derivations in `> [!example]- Deep Dive: <Title>`.
5. **Archetype and CS gates:** Confirm Non-STEM isolation on humanities, and verify all **15 CS capability gates** on CS notes.
6. **Multi-visual coverage:** Confirm `deep` notes include **2 to 7 distributed visuals** with 3-part framing when `R-S0` permits visuals.
7. **Visual correspondence:** Match prose walkthroughs and printed observation checks against inspected images or valid `mermaid` labels.
8. **Late-section depth and flow:** Confirm late sections preserve full worked depth and smooth narrative bridges.
9. **Misconceptions and practice:** Confirm 4-part error blocks and end-of-chapter problems that use fresh inputs.
10. **Source and safety:** Enforce `R-S0`–`R-I` permissions and [safety.md](../overlays/safety.md) limits.
11. **Companion acceptance (`COMP-001`):** Score labs and mastery packs independently (`>= 90/100` floor, zero critical defects); theory scores never accept companions.
12. **Post-save check:** Reopen saved files to confirm metadata, heading anchors, wikilinks, and honest 8-layer rendering disclosure.

### Hard Blockers and Bounded Repair

Block acceptance if any hard blocker remains. Hard blockers are factual or math errors, untaught constructs, hidden objective proofs, Non-STEM leakage, unsafe steps, fabricated outputs, or deny-rule failures.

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
