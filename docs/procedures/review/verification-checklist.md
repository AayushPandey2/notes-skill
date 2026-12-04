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
- Check topic-level `lab_eligibility`, justified omissions, validated lab/assessment family maps and source overrides; no lab for purely conceptual humanities. Check parent, sibling and MOC navigation against actually deliverable members, including partial writes.
- Confirm active [source-fidelity.md](../sourcing/source-fidelity.md) permissions (`strict`, etc.) and video transcript-only limits ([video-notes.md](../../blueprints/formats/video-notes.md)) were respected, unconfirmed claims carry `[UNVERIFIED]`, and unverified gaps are disclosed honestly.

### `VERIFY-3` — Disciplinary Completeness & Misconception Boundaries (Before Saving)
- Verify active primary/secondary `docs/blueprints/subjects/` obligations ([subject-registry.yaml](../../dispatch/subject-registry.yaml)) and domain-appropriate examples/misconceptions ([subject-theory-profiles.md](../../blueprints/components/subject-theory-profiles.md) only when activated), confirming unrelated subject rules (e.g., ML datasets, unrequested Rust) did not leak.
- Check the task selected in [educational approach planning](../authoring/adaptive-engine.md#0-educational-approach-before-drafting) with answers or hints hidden. Identify passages that teach each consequential decision or inference. For a computational chapter, inspect whether a fresh mixed case requires method choice and whether the main note supports the choice, working, and check. For a proof, interpretation, or practical task, find the corresponding reasoning, evidence, or procedure. If the note only supports following a worked answer, repair the earliest missing teaching move. Match the test to the requested scope and source permissions.
- Review teaching efficiency by asking what each major section enables. Classify the material internally as essential, useful, optional, redundant or irrelevant. Keep essential bridges and useful depth, place optional material where it does not delay the objective, and remove redundancy or irrelevant detail. Replace a prose inventory with a representative example, figure or reference table when it makes the learning task easier.

### `VERIFY-4` — Lab Correctness, Experiment Integrity & Safety Compliance (Before Saving)
- Score labs and mastery/assessment companions separately using [companion-rubrics.md](companion-rubrics.md) (COMP-001). Verify family coverage, approach explanation, complete professional solutions, relevant alternatives and domain gates; run the bounded Generate → Audit → Repair → Re-audit loop. A theory score cannot accept a companion.
- Confirm [SKILL.md](../../../SKILL.md#scriptorium) (absolute zero-SVG/local-plot ban alongside permitted safe sandboxed educational code verification outside the vault/repo) and any active [security](../safety/security-education.md) or [physical-lab](../safety/physical-lab-safety.md) boundaries. For programming examples, labs, or implementations, verify actual compiled/executed `stdout`/`stderr` outputs and compiler error diagnostics whenever safe host compilers/interpreters exist (explicitly distinguishing verified runnable programs, unexecuted fragments/pseudocode, and `[INTENTIONALLY INVALID / BUGGY]` snippets); otherwise apply [lab integrity rules](../authoring/experimental-lab.md) and mark `Source and static review only; not compiled or executed here.`

### `VERIFY-5` — Presentation, Mathematics, Visuals, Metadata, Links & Bounded Acceptance (Before Saving)
- Check the draft against the canonical editorial contract in [authoring_rules.md](../../../core/authoring_rules.md) (`FMT-001`) and [properties policy](../../properties/properties-policy.md). Apply [revision-and-linking.md](../updating/revision-and-linking.md) when revising existing notes, emitting multi-artifact bundles, or writing internal vault wikilinks (skip for genuinely standalone new compact notes containing no vault wikilinks). For substantive mathematics, read with folds closed and open, then apply [math_gates.md](../../../core/math_gates.md) (`MATH-001`), including dedicated display-math delimiters, per-row `aligned` width control, full-precision numerical consistency (`\approx`), adaptive deduplicated worked examples, and separated unseen inference when it is taught. Apply [representations.md](../authoring/representations.md) (`VIS-001`) and verify `V01`–`V14` strict visual media compliance (verified web raster `PNG`/`JPEG`/`JPG`/`WebP` + native Obsidian `mermaid` only; zero standalone SVG or locally generated visuals).

#### Mandatory Structural Checks (`F01`–`F23`) & Visual Media Checks (`V01`–`V14`)
Verify every generated note against all 23 mandatory structural checks (`F01`–`F23`—hard requirements where Critical/Major failures block unconditional acceptance), the 14 strict visual media checks (`V01`–`V14` in [representations.md](../authoring/representations.md)), and the 28 contextual editorial heuristics (`E01`–`E28` plus Section 4 False-Positive Guardrails in [educational-editor.md](educational-editor.md)):

| ID | Mandatory Structural Check | ID | Mandatory Structural Check |
|---|---|---|---|
| `F01` | Valid UTF-8 source without replacement chars | `F13` | No unintended empty sections |
| `F02` | Valid line-1 YAML frontmatter (no duplicate keys) | `F14` | No unresolved placeholders (`<Topic>`, `TBD`, `[insert ...]`) |
| `F03` | Exactly one document-level `H1` title | `F15` | No conflicting duplicated heading anchors |
| `F04` | Valid `H1`–`H4` hierarchy & consistent doc numbering | `F16` | Valid file paths (no `..` traversal or invalid/missing local links) |
| `F05` | Valid internal navigation (`[[#Heading]]`, `[label](#anchor)`), anchor-safe headings (no bare `__dunder__` or `$...$`), & URL-escaped parentheses (`%28`/`%29`) | `F17` | Required single blank-line block separation (no stacked blank lines) |
| `F06` | Balanced code fences (matching delimiter char and length) | `F18` | Consistent LF line endings, no unintended tabs, final newline |
| `F07` | Balanced math delimiters & dedicated `$$` delimiter lines | `F19` | Valid math environment nesting (`\begin{...}`/`\end{...}`, balanced `{}`) |
| `F08` | Valid table structure (valid separators, uniform column counts) | `F20` | Preservation of required mathematical & educational content |
| `F09` | Valid Obsidian callout syntax, `>` spacing, plain-text titles (no raw `$...$`), & objective-proof visibility | `F21` | Honest visual provenance (complete record; no generic image claimed as custom data) |
| `F10` | Valid list indentation & ordered-list continuity | `F22` | Strict visual allowlist (zero standalone `.svg`/local plots; valid `mermaid`) |
| `F11` | No accidental trailing whitespace (preserve intentional `  ` breaks) | `F23` | Accurate 8-layer validation status & `scoring_coverage` reporting |
| `F12` | Valid local web raster references (`PNG`/`JPEG`/`JPG`/`WebP` signature, path, alt text) | | |

| ID | Strict Visual Media Check (`V01`–`V14`) | ID | Strict Visual Media Check (`V01`–`V14`) |
|---|---|---|---|
| `V01` | No standalone `.svg`/`.svgz` assets in generated note or package | `V08` | All referenced local image paths resolve cleanly |
| `V02` | No raw inline `<svg>` markup (inert lesson code exempted) | `V09` | Verified source page attribution present (plus creator/license when stated) |
| `V03` | No `data:image/svg+xml` or Base64 SVG data URIs | `V10` | Balanced ` ```mermaid ` fences |
| `V04` | No remote SVG embeds | `V11` | Supported, valid Mermaid syntax & semantic accuracy |
| `V05` | Actual binary raster signature matches `PNG`/`JPEG`/`JPG`/`WebP` | `V12` | No prohibited diagram formats (AI art, ASCII, HTML canvas) |
| `V06` | Images from verified open-web educational/supplied sources (never Wikipedia-only) | `V13` | No unresolved image placeholders or misleading data claims |
| `V07` | No locally generated plots/PNGs or SVG-to-PNG conversions | `V14` | Visual media allowlist enforced over host capabilities/presets |

#### Eight Rendering Layers & Actionable Finding Format
Evaluate and report the eight rendering layers distinctly—**never claim live Obsidian desktop/mobile, theme, or responsive rendering passed from static source inspection or generic Markdown preview alone**:
- *Static / preview layers:* **(1)** Source syntax inspection, **(2)** Structural Markdown validation, **(3)** Mathematical parser / static environment balance, **(4)** Generic rendered preview *(when run)*.
- *Renderer / visual / device layers (inspect rendered HTML/target preview whenever possible; mark `unverified` or `blocked` honestly if host live rendering is unavailable):* **(5)** Target Obsidian rendering, **(6)** Light/dark/high-contrast theme compatibility, **(7)** Responsive layout across representative widths (`360` / `430` / `640` / `900` / `1200` px—inspecting every image asset, LaTeX math block, table overflow, callout collapse behavior, Mermaid node wrapping/diagram parity, and internal navigation), **(8)** Human or model-assisted visual inspection.

Record findings with actionable specificity (never vague `"Formatting could be improved"`), aligned with the Structured Defect Contract in [adversarial-theory-review.md](adversarial-theory-review.md):
- `Rule ID` · `File` · `Line or Section` · `Finding` · `Educational Consequence` · `Severity` (`critical` / `major` / `moderate` / `minor` by actual impact) · `Evidence` · `Concrete Correction` · `Acceptance Evidence` · `Validation Status`.

**Ten Independent Educational Acceptance Gates (Gates A–J):** Check each applicable gate against concrete passages before approving the artifact; mark a gate inapplicable only when genuinely outside the resolved format or strict-source scope:

| Acceptance Gate | Observable Evidence Required |
|---|---|
| **Gate A — Scope completeness, Dynamic Skeleton & flexible balance** | `educational_skeleton` validated prior to drafting ([adaptive-engine.md](../../procedures/authoring/adaptive-engine.md) §1A); central learning objectives developed proportionally using flexible starting heuristics (never rigid word-count quotas): procedural math (~70–80% practical starting preference + Question-Family Discovery), **CS & programming** domain-adaptive model (zero fixed code-to-theory %, prioritizing independent capability), applied quantitative systems (~50–70% practical starting preference), proof/conceptual theory (~50–70% conceptual starting preference), and **Non-STEM Isolation** on humanities/social science topics |
| **Gate B — Beginner accessibility, micro-skeletons & syntax-first progression** | Concise visually informative opening and jargon-free `## Learning Objectives` before dense formalism; visible assumed prerequisites; simpler baselines precede upgrades; concept-level micro-skeletons guide natural prose without boilerplate headings; for CS/programming, generic syntax templates (required vs. optional elements) and token-by-token explanations precede minimal fragments, individual operations, and complete programs (zero untaught constructs—including `param=default`, `import`, `None`, table cells, or collapsed blocks); technical terms, qualifiers, and operators unpacked at first use |
| **Gate C — Self-contained understanding, operation & question-family coverage** | Essential prerequisites, terminology, symbols, API signatures/headers/returns/ownership, Operation-Coverage Plans (CS), Question-Family Discovery + Method-Selection Intelligence (math/multi-method topics), and governing assumptions taught locally without forcing external note lookups or offloading beginner essentials/practice to companion labs/cheatsheets (or disclosed honestly under strict sources) |
| **Gate D — Theory quality** | Causal mechanisms and why-level reasoning explain how inputs transform, what changes under altered conditions, and what multi-step iterative rounds carry over |
| **Gate E — Mathematical quality** | Equations are accurate, mathematical tools/approximations/verification techniques (such as implicit differentiation) are motivated and taught before use with zero forward-reference inversions, abbreviations and symbols are defined locally before formulas and listed individually in `Notation Reference` when quantitative breadth warrants one (guarding any reused letters explicitly), primary definitions stand out cleanly, `aligned` blocks keep uniform `&=` alignment and `\frac` with clean rendered/mobile width (`~55–65` chars/row static fallback heuristic, `~45` in callouts, `~75` single-line `$$`, `~50` in table formula cells), numerical precision is consistent (`=` vs. `\approx` on rounded displays), consequential derivations keep transparent 1-line bridges, and results are interpreted |
| **Gate F — Visual quality** | **Learning-Objective Visual Contract** recorded using the Domain-to-Visual Function Matrix; `3–5` open-web candidates compared through **actual image inspection**, the **9-point Mandatory Image Eligibility Gate**, the **8-criterion Pedagogical Image Quality Rubric**, and the **Explanatory-Burden Test**; verified web raster (`PNG`/`JPEG`/`JPG`/`WebP`) / supplied raster figures and concise native Obsidian `mermaid` diagrams (`VIS-001`: `2–5` word branching labels, HTML-free, double-quoted node labels whenever containing `( )`/`=`/punctuation, `TD` for `>= 4` nodes, edges connecting to internal node IDs rather than `subgraph` IDs, `>= 2` exits per diamond, cleanly separated distinct phases/factories) or structured memory-layout tables where spatial precision demands them, with **verified literal styling** (`horizontal`/`vertical`, `solid`/`dashed`, all visible labels/curves), blank lines before list items matching stated counts, **figure-directed lead-in + observation prompt + caption + complete post-figure walkthrough (quoting prose node labels, never backticks on non-code labels) on EVERY figure and EVERY Mermaid diagram**, compact descriptive links, and attribution—**zero standalone SVG, inline SVG, local plots, AI images, or ASCII graphs** |
| **Gate G — Example, trace & 4-part inline misconception quality** | Adaptive worked traces (without duplicated parameter metadata), structured datasets, detailed first transitions, compact iteration & final summary tables (with complete post-update objective/state values for every listed step), explicit separation of distinct operational phases, separated unseen-observation inference where applicable, concept-level 4-part inline misconception contrasts (wrong belief, why tempting, why it fails, correction) + prerequisite-safe diagnostic checks, and for CS/programming: incremental worked problem solving, consistent execution/memory traces, inline 5-part error demonstrations, and defensive edge-case analysis |
| **Gate H — Writing & presentation** | Calm university-textbook prose (no compressed research-paper shorthand, repetitive transitions, back-to-back unbridged callouts, repeated sublabel templates, bold pseudo-headers beside `####`, or banned meta-headings), clean YAML, structured callouts, compact `<= 5`-col tables (`<= 1` formula/cell), promoted evaluation/variant/limitation `H3` subsections, Mermaid/structured closing mental model, and navigable whitespace |
| **Gate I — Independent understanding, method selection & domain rubric pass** | Main note teaches Method-Selection Intelligence (recognition matrices, look-alike traps, unlabeled transfer tasks), Objective-to-Evidence practice with 4-stage guidance fading inside the main note; **100% pass across all applicable Conditional Domain Capability Gates** (including 14 CS Capability Gates where CS applies); theory note, experimental lab, and cheat sheet remain mutually consistent |
| **Gate J — Integrity & verbatim code verification** | Active safety rules, verbatim standalone code compilation/execution in external scratch dir when compilers exist (including intentional diagnostic verification and UB-vs.-guarantee precision) vs. honest static review when unavailable (zero fabricated test claims), `source_policy` boundaries, strict visual media allowlist (`V01`–`V14`), verified raster signature, zero stripped watermarks or watermarked stock previews, honest visual provenance & source attribution, valid metadata, and verified internal wikilinks/embeds all pass |

**Acceptance threshold, Critical Defect Override & Final Learner-Experience Test:** Comprehensive `M1` notes require an overall verified rubric score **`>= 90/100` minimum floor** (targeting **`>= 95/100` excellence** with `>= 90%` per applicable dimension; floor `>= 85%` per dimension and `Conceptual clarity and technical accuracy >= 95%`), `100%` pass on applicable domain capability gates, explicit `scoring_coverage`, and **zero unresolved Critical failures** under the single canonical [theory rubric](theory-rubric.md) (`RUB-001`). **Never accept an educationally incomplete note merely because its YAML, LaTeX delimiters, callouts, and isolated equations look structurally clean.** Reject any draft regardless of aggregate score if it contains an unresolved Critical defect or **Mandatory Rejection Condition**: serious factual misinformation, consequential mathematical errors (including invalid bounds, wrong equality/tie-policy logic, or empirical tendencies stated as monotonic guarantees), **technical regressions** (silently dropping established derivations, qualifications, or final-step results during editorial/visual passes), missing essential prerequisites, **unexplained syntax, operators, APIs, formulas, or symbols**, **severe beginner accessibility failures** (such as an analogy-to-formalism cliff, unconditional minimal-program-first jump over unfamiliar syntax, untaught constructs in exercises, or unexplained composite operators), **major omissions in the declared curriculum** (omitted core question families, omitted operation coverage, or compressed late sections), **Non-STEM template leakage**, **any prohibited standalone SVG asset (`.svg`/`.svgz`, inline SVG, SVG data URI, remote SVG, SVG-to-PNG conversion)**, **any prohibited locally generated plot/PNG, prohibited plotting/visual/unsafe script execution, or AI image generation**, **Mandatory Image Eligibility Gate failure** (wrong concept/abstraction stage, unreadable required labels, contradicting prose), **invalid essential Mermaid diagram**, **broken or unverified local image references**, **misleading custom-data claims on generic web figures**, fabricated visual provenance or sources, source-integrity violations, **essential reasoning or declared-objective proofs hidden entirely in collapsed folds or delegated to companion notes**, **unsupported rendering or image-inspection claims**, or serious safety/authorization violations. Ask the final learner-experience test before finalizing: *"Could a motivated beginner with the declared starting knowledge read this chapter independently, understand why the subject works, follow its mathematics, recognize which method or syntax applies, interpret its figures, and solve representative unfamiliar problems?"* Whenever a verified defect appears—especially a mathematical or numerical error—trace to its earliest occurrence, repair the governing equation/calculation first, propagate the fix through all dependent prose, examples, summary tables, figures, and companions (never patching only a final number), re-verify affected dimensions, and disclose remaining limitations honestly. Apply the strict publication transitions below—never downgrade unresolved Critical defects into ordinary limitations or inflate scores to exit the refinement loop.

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
  domain_classification: <domain / subdomain / granular knowledge_types>
  skeleton_validated: <true | false>
  target_depth: <0-5>
  artifact_status:
    - artifact: <role and intended path from the resolved plan>
      status: <accepted | accepted_with_disclosed_limitations | repair_required | omitted | blocked>
      rubric: <RUB-001 | COMP-001-lab | COMP-001-assessment | not_applicable>
      score: <earned/100 | not_scored>
      critical_defects: []
      evidence: []
      reviewer: <independent_context | author_self_review>
  review:
    theory: <not_applicable | not_reviewed | manually_reviewed | independently_reviewed>
    domain_rubric: <passed | failed | not_applicable>
    refinement_passes: <0 | 1 | 2 | 3>
    mathematics: <manually_checked | not_applicable>
    code_execution: <not_performed | verified_scratch>
    external_execution_evidence: <none | user_supplied | published>
    image_inspection: <not_applicable | unavailable | host_inspected_image>
  rendering_layers_verified: []
  rendering_layers_unverified: []
  scoring_coverage: <e.g., "100%" or "85% (live Obsidian rendering & responsiveness unverified)">
  unresolved_gaps: []
```

## Post-Publication Stage (`VERIFY-6` — After Saving, invoked at `AUTHOR-8`)

### `VERIFY-6` — Actual Saved-File Integrity (After Saving)
- Reopen actual saved files and check: (1) the applicable metadata profile or preservation rule, (2) local asset targets and valid embeds, (3) exact intra-note `[[#Heading]]` TOC alignment against the final saved headings (reconciling any heading edited during review) and cross-note wikilinks, (4) absence of unedited internal verification monologues or unpropagated conflicting numbers, and (5) preservation of unrelated user content. On a partial write, reconcile links in the saved artifacts under the [link policy](../updating/revision-and-linking.md) and report which files exist.
