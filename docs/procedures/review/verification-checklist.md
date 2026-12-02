# Six-Stage Verification Gate & Bounded Acceptance

Before saving, apply the applicable checks in stages 1–5 in a single proportionate manual review and resolve an acceptance decision. Apply stage 6 to actual writes. For compact artifacts, check correctness, scope, source fidelity, presentation and links without opening unrelated review or lab policies. Report only the checks performed (do not claim a check occurred merely because its policy was loaded). Follow safety and authorization throughout.

## Verification & Evaluation Roles
Distinguish these six distinct activities cleanly:
1. **Authoring:** Composing learning units and examples.
2. **Sequential beginner review (closed-fold):** Start-to-finish beginner pass fixing the earliest unresolved gap before dependent sections.
3. **Open-fold mathematical & technical inspection:** Checking derivations, bounds, code snippets, visuals, and citations with folds open.
4. **Artifact acceptance (`VERIFY-1`–`VERIFY-5` + Gates A–J):** Resolving the pre-save publication decision below (this is **author self-review** unless a separate reviewer context ran).
5. **Post-publication saved-file inspection (`VERIFY-6`):** Reopening written vault/disk files to verify saved metadata, links, and assets.
6. **Independent review:** Blind, evidence-cited evaluation using the canonical rubric in [theory-rubric.md](theory-rubric.md).

## Pre-Publication Stages (`VERIFY-1`–`VERIFY-5` — Before Saving, invoked at `AUTHOR-7`)

### `VERIFY-1` — Subject, Theory, Evidence & Editorial Correctness (Before Saving)
- Check actual passages against their intended objectives and support. For substantive theory, use [the theory contract](../../../core/theory_quality_contract.md); apply [claim verification](../sourcing/claim-verification.md), [editorial review](educational-editor.md) and [adversarial review](adversarial-theory-review.md) when applicable. Assess mathematical soundness here and inspect mathematical presentation in `VERIFY-5`.

### `VERIFY-2` — Artifact Selection & Source Compliance (Before Saving)
- Verify emitted files against the **resolved `artifact_plan`** ([adaptive-engine.md](../authoring/adaptive-engine.md), `artifact_policy` in [master-registry.yaml](../../dispatch/master-registry.yaml)), active `docs/blueprints/formats/` + presets, and explicit user overrides—confirming no unsupported companion labs/cheatsheets were emitted under `M3`, `M4`, `M6`, `M7`, `/scribe-ytnotes`, standalone `M5`, single-file requests, or restrictive `strict` sources.
- Confirm active [source-fidelity.md](../sourcing/source-fidelity.md) permissions (`strict`, etc.) and video transcript-only limits ([video-notes.md](../../blueprints/formats/video-notes.md)) were respected, unconfirmed claims carry `[UNVERIFIED]`, and unverified gaps are disclosed honestly.

### `VERIFY-3` — Disciplinary Completeness & Misconception Boundaries (Before Saving)
- Verify active primary/secondary `docs/blueprints/subjects/` obligations ([subject-registry.yaml](../../dispatch/subject-registry.yaml)) and domain-appropriate examples/misconceptions ([subject-theory-profiles.md](../../blueprints/components/subject-theory-profiles.md) only when activated), confirming unrelated subject rules (e.g., ML datasets, unrequested Rust) did not leak.

### `VERIFY-4` — Lab Correctness, Experiment Integrity & Safety Compliance (Before Saving)
- Confirm the [root non-execution rule](../../../SKILL.md#scriptorium) and any active [security](../safety/security-education.md) or [physical-lab](../safety/physical-lab-safety.md) boundaries. For a lab or implementation, inspect the actual trace and snippets using the applicable [lab integrity rules](../authoring/experimental-lab.md) and selected practical guidance.

### `VERIFY-5` — Presentation, Mathematics, Visuals, Metadata, Links & Bounded Acceptance (Before Saving)
- Check the draft against the canonical editorial contract in [authoring_rules.md](../../../core/authoring_rules.md) (`FMT-001`) and [properties policy](../../properties/properties-policy.md). Apply [revision-and-linking.md](../updating/revision-and-linking.md) when revising existing notes, emitting multi-artifact bundles, or writing internal vault wikilinks (skip for genuinely standalone new compact notes containing no vault wikilinks). For substantive mathematics, read with folds closed and open, then apply [math_gates.md](../../../core/math_gates.md) (`MATH-001`), including vertical alignment and table rules. If an artifact needs figures, apply [representations.md](../authoring/representations.md) (`VIS-001`) and confirm each required asset is inspected and ready to publish.

#### Mandatory Structural Checks (`F01`–`F20`) & Editorial Heuristics (`E01`–`E20`)
Verify every generated note against all 20 mandatory structural checks (`F01`–`F20`—hard requirements where Critical/Major failures block unconditional acceptance) and evaluate the 20 editorial heuristics (`E01`–`E20` in [educational-editor.md](educational-editor.md)—configurable review triggers, never blind auto-rejections):

| ID | Mandatory Structural Check | ID | Mandatory Structural Check |
|---|---|---|---|
| `F01` | Valid UTF-8 source without replacement chars | `F11` | No accidental trailing whitespace (preserve intentional `  ` hard breaks) |
| `F02` | Valid line-1 YAML frontmatter (no duplicate keys) | `F12` | Valid local asset references (existence, path, case, dimensions) |
| `F03` | Exactly one document-level `H1` title | `F13` | No unintended empty sections |
| `F04` | Valid `H1`–`H4` hierarchy (no skips, bold pseudo-headings, or numbering drift) | `F14` | No unresolved placeholders (`<Topic>`, `TBD`, `[insert ...]`) |
| `F05` | Valid internal navigation (`[[#Heading]]`, `[label](#anchor)`) | `F15` | No conflicting duplicated heading anchors |
| `F06` | Balanced code fences (matching delimiter char and length) | `F16` | Valid file paths (no `..` traversal or invalid/missing local links) |
| `F07` | Balanced math delimiters (`$` / `$$`, flush-left display blocks) | `F17` | Required single blank-line block separation (no stacked blank lines) |
| `F08` | Valid table structure (valid separators, uniform column counts) | `F18` | Consistent LF line endings, no unintended tabs, final newline |
| `F09` | Valid Obsidian callout syntax (`> [!type]`, quoted interior lines) | `F19` | Valid math environment nesting (`\begin{...}`/`\end{...}`, balanced `{}`) |
| `F10` | Valid list indentation & ordered-list continuity | `F20` | Preservation of required mathematical and educational content |

#### Seven Rendering Layers & Actionable Finding Format
Evaluate and report the seven rendering layers distinctly—**never claim live Obsidian desktop/mobile rendering passed from static source inspection or generic Markdown preview alone**:
- *Static / source layers:* **(1)** Markdown source quality, **(2)** Markdown syntax correctness, **(3)** Static mathematical syntax & environment balance.
- *Renderer / device layers (mark `unverified` unless live rendered):* **(4)** Target Obsidian renderer behavior, **(5)** Light/dark/custom theme presentation, **(6)** Desktop readability, **(7)** Mobile narrow-screen readability.

Record findings with actionable specificity (never vague `"Formatting could be improved"`):
- `Rule ID` · `File` · `Line or Section` · `Finding` · `Severity` (`critical` / `major` / `moderate` / `minor` by actual impact) · `Evidence` · `Recommended Correction` · `Validation Status`.

**Ten Independent Educational Acceptance Gates (Gates A–J):** Check each applicable gate against concrete passages before approving the artifact; mark a gate inapplicable only when genuinely outside the resolved format or strict-source scope:

| Acceptance Gate | Observable Evidence Required |
|---|---|
| **Gate A — Scope completeness** | Central learning objectives developed proportionally (`M1` covers foundations/baselines, core mechanism, task types/variants, practical usage, limitations, comparisons, and primary sources rather than collapsing into a summary) |
| **Gate B — Beginner accessibility** | Plain-language intuition opens before dense jargon; simpler baselines precede upgrades; mathematical progression and technical terms are introduced cleanly |
| **Gate C — Self-contained understanding** | Essential prerequisites, terminology, symbols, and governing assumptions are taught locally within declared scope without forcing external note lookups (or disclosed honestly under strict sources) |
| **Gate D — Theory quality** | Causal mechanisms and why-level reasoning explain how inputs transform, what changes under altered conditions, and what multi-step iterative rounds carry over |
| **Gate E — Mathematical quality** | Equations are accurate, mathematical tools/approximations are motivated and taught before use, governing models match worked examples, consequential derivation steps stay visible with folds closed, and results are interpreted |
| **Gate F — Visual quality** | Applicable visual learning objectives (determined from educational need even without explicit `"image"` prompts) are covered with verified, locally inspected web-sourced or supplied visuals distributed beside relevant prose with Before/Image/Caption/After teaching—never generated images, AI art, custom SVG, rendering scripts, Mermaid, or ASCII; a `0`-asset text fallback is allowed only when `external_visuals` is prohibited, host acquisition/persistence is unavailable, or actual image-search queries failed and are logged honestly (`accepted_with_disclosed_limitations` max) |
| **Gate G — Example quality** | Worked traces and contrasting/boundary/failure examples demonstrate mechanisms accurately with complete arithmetic and unseen-input inference |
| **Gate H — Writing & presentation** | Calm university-textbook prose (no compressed research-paper shorthand or banned meta-headings), clean YAML, Obsidian callouts, compact tables, and navigable whitespace |
| **Gate I — Independent understanding** | Checkpoints and problem/diagnosis/transfer framing equip the learner to reason and apply concepts on unfamiliar cases when permitted |
| **Gate J — Integrity** | Active safety rules, non-execution rule, `source_policy` boundaries, accurate attribution, valid metadata, and verified internal wikilinks/embeds all pass |

**Acceptance threshold, Critical Defect Override & Final Learner-Experience Test:** Comprehensive `M1` notes require an overall manual rubric score $\ge 85/100$, $\ge 4/5$ in applicable essential dimensions, and **zero unresolved Critical defects** under the single canonical [theory rubric](theory-rubric.md). **Never accept an educationally incomplete note merely because its YAML, LaTeX delimiters, callouts, and isolated equations look structurally clean.** Reject any draft regardless of aggregate score if it contains an unresolved Critical defect: serious factual misinformation, consequential mathematical errors (including invalid bounds, wrong equality/tie-policy logic, or empirical tendencies stated as monotonic guarantees), missing essential prerequisites, **severe beginner accessibility failures** (such as an analogy-to-formalism cliff or unexplained composite operators), **major omissions in the declared curriculum** (or compressed late sections), **prohibited image generation** (any AI/native-generated image, programmatic plot, custom SVG, or redrawn figure), **visually rich comprehensive chapters passing with only one token image or placeholder embeds**, fabricated visual assets or sources, source-integrity violations, **essential reasoning hidden in collapsed folds or delegated to companion notes**, or serious safety/authorization violations. Ask the final learner-experience test before finalizing: *"Could a motivated beginner with the declared starting knowledge read this chapter independently, understand why the subject works, follow its mathematics, interpret its figures, and solve representative unfamiliar problems?"* Whenever a verified defect appears—especially a mathematical or numerical error—trace to its earliest occurrence, repair the governing equation/calculation first, propagate the fix through all dependent prose, examples, summary tables, figures, and companions (never patching only a final number), re-verify affected dimensions, and disclose remaining limitations honestly. Apply the strict publication transitions below—never downgrade unresolved Critical defects into ordinary limitations.

- **Bounded Acceptance & Publication Transitions:** Distinguish planning status (`planned`, `omitted`), quality-review status (`accepted`, `accepted_with_disclosed_limitations`, `repair_required`, `blocked`), publication decision (`published`, `withheld`), and filesystem write outcome (`written`, `partial_write`, `write_failed`—an `accepted` artifact can still fail on write, and a successful write never proves acceptance). Resolve acceptance per artifact in `artifact_plan` instead of looping indefinitely when sources or tools remain unavailable:

| Artifact Acceptance Status | Required Publication Action |
|---|---|
| `accepted` | Publish authorized artifact to approved destination (`published`) and run `VERIFY-6` |
| `accepted_with_disclosed_limitations` | Publish only permitted, supported content with explicit disclosure (allowed **only** when zero unresolved Critical defects remain) |
| `repair_required` | Repair affected content and downstream bundle dependencies, then re-review; **do not publish** |
| `blocked` | **Do not publish** or represent the blocked artifact as completed; explain what blocks completion |
| *No new evidence / host capability available* | **Stop repeated repair attempts** and finalize either `accepted_with_disclosed_limitations` (non-Critical gaps only) or `blocked` (if Critical) |

- **Per-Artifact Bundle Acceptance:** Evaluate each planned artifact independently (`omitted` denotes an artifact intentionally excluded by `artifact_plan` or source permissions, distinct from `blocked` for a planned artifact that fails completion/integrity). An `accepted` (or eligible `accepted_with_disclosed_limitations`) main note may publish when a companion artifact is `blocked` or `omitted` **only if**: (1) the main note is independently valid within declared scope, (2) its essential educational and source requirements remain satisfied, (3) unsupported reciprocal companion links are removed or corrected before saving, and (4) the omitted companion is disclosed honestly.

- **Minimal Internal Quality Manifest:** Maintain this status record internally during normal generation (never create an extra vault file per note; expose a concise summary only if the user requests an audit or detailed verification report):

```yaml
quality_manifest:
  requested_scope: <topic and active format/preset>
  target_depth: <0-5>
  artifact_status:
    - artifact: <role and intended path from the resolved plan>
      status: <accepted | accepted_with_disclosed_limitations | repair_required | omitted | blocked>
  review:
    theory: <not_applicable | not_reviewed | manually_reviewed | independently_reviewed>
    mathematics: <manually_checked | not_applicable>
    code_execution: not_performed
    external_execution_evidence: <none | user_supplied | published>
    image_inspection: <not_applicable | unavailable | host_inspected_image>
  unresolved_gaps: []
```

## Post-Publication Stage (`VERIFY-6` — After Saving, invoked at `AUTHOR-8`)

### `VERIFY-6` — Actual Saved-File Integrity (After Saving)
- Reopen actual saved files and check: (1) the applicable metadata profile or preservation rule, (2) local asset targets and valid embeds, (3) exact intra-note `[[#Heading]]` TOC alignment against the final saved headings (reconciling any heading edited during review) and cross-note wikilinks, (4) absence of unedited internal verification monologues or unpropagated conflicting numbers, and (5) preservation of unrelated user content. On a partial write, reconcile links in the saved artifacts under the [link policy](../updating/revision-and-linking.md) and report which files exist.
