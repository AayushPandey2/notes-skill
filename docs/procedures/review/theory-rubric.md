# Canonical Theory Quality Rubric (`M1` & Comprehensive Theory)

*Single canonical authority for the 10-dimension `M1` theory quality rubric used in `VERIFY-5` runtime self-review ([verification-checklist.md](verification-checklist.md)). Apply criteria proportionally to the intended artifact (`M1`/`M2` theory vs. strict-source note) rather than penalizing material intentionally omitted by `artifact_plan` or `source_policy`.*

## 1. Evidence & Scoring Scale

Every criterion requires **citing concrete output passages**. Author self-attestation (e.g., *"I verified this checklist"*) never counts as passing evidence.

- **Rating scale (`0–5` per applicable dimension):** `0` *missing or fundamentally wrong* · `1` *seriously deficient* · `2` *partially adequate* · `3` *competent* · `4` *strong* · `5` *exceptional*.
- **Proportional normalization:** Exclude genuinely inapplicable dimensions (such as mathematical derivations in pure history) and normalize remaining weights proportionally—never declare visual teaching inapplicable on a visually rich topic without documented retrieval-failure justification.
- **Passing threshold (`M1`):** Weighted score **`>= 85/100`** and **`>= 4/5` in applicable essential dimensions**, with **zero unresolved Critical defects**. Classify applicability before grading using objective scope (never by weight alone):
  - *Universally essential (`>= 4/5`):* `Beginner Accessibility`, `Self-Contained Knowledge`, `Theory Completeness`, `Factual Accuracy`, `Conceptual Reasoning`.
  - *Objective-dependent essential (`>= 4/5` when applicable; mark inapplicable when outside topic/source bounds):* `Mathematical Teaching` (consequential math/derivations), `Examples & Independent Application` (worked traces or independent problem solving), `Visual Teaching` (visually rich & asset-permitted).
  - *Supporting (contribute to the `>= 85/100` aggregate and remain subject to Critical Defect Overrides, without a separate numeric floor):* `Writing Tone & Continuity`, `Formatting & Reading Experience`.

## 2. Author Self-Review vs. Independent Evaluation

- **Author Self-Review (`VERIFY-5` runtime check):** Check generated passages against every applicable dimension below before saving and honestly disclose when no independent reviewer context evaluated the work.
- **Independent Review:** When grading externally, use anonymized candidate outputs in a separate reviewer context without author self-attestation, grading strictly from observed passages.

## 3. Ten Weighted Dimensions & Mandatory Integrity Overrides

| Dimension (M1 Weight) | Pass Standard (Cite Supporting Passage) | Critical Defect / Override Trigger |
|---|---|---|
| **Beginner Accessibility (`15%`)** | Opens with plain-language intuition, concrete scenario, and simpler baseline before dense formalism; paces complexity without confounding simpler words with accessibility | Opens with jargon-heavy reference summary assuming unintroduced prerequisites or invokes untaught tools/methods (e.g., analogy-to-formalism cliff or unexplained composite operators) |
| **Self-Contained Knowledge (`10%`)** | Teaches essential terminology, symbols, central mechanisms, core math ops, assumptions, derivations, and limits locally within declared scope without external-note dependence | Relies on external links or bare `Prerequisites:` lists to supply essential unmastered knowledge |
| **Theory Completeness (`15%`)** | Core concepts reach target depth (`Level 3–5`); comprehensive `M1` covers foundations/baselines, mechanism, key task types/variants, practical config, limitations, comparisons, and primary references | `M1` note degenerates into a narrow formula summary omitting central pillars, leaves core mechanisms at `Level 1–2`, or compresses late sections |
| **Factual Accuracy (`10%`)** | Definitions, theorems, equations, library behaviors, version caveats, and misconceptions match authoritative subject truth | Any Critical factual error, wrong sign/operator, library-variant conflation, or unqualified overclaim (including empirical tendencies stated as monotonic guarantees) |
| **Mathematical Teaching (`15%`)** | Motivates formulas before introducing them, climbs the abstraction ladder cleanly, explains equation anatomy/operations, keeps milestones/assumptions visible with folds closed, completes derivations | Formula dumping, skipped derivation/algebraic jumps, dimension/normalization/bound/tie-policy error, stipulated definition treated as theorem, or fold-only essential reasoning |
| **Conceptual Reasoning (`10%`)** | Establishes need, causal mechanism (*how* and *why*), conceptual discrimination, state carryover, and interpretation independently of bare equations | Technically correct definition or topic mention substitutes for causal explanation or confuses commonly conflated terms |
| **Visual Teaching (`8%`)** | Evaluates concept-level **Visual Learning Contracts** proactively across substantive chapters, comparing 3–5 candidates via actual image inspection (`unavailable_unverified` if unsupported), the 9-point eligibility gate, the 8-criterion pedagogical rubric, and the **Explanatory-Burden Test**—selecting **exclusively (1) intuition-first, abstraction-matched open-web educational raster images (`PNG`/`JPEG`/`JPG`/`WebP`) / supplied raster figures and (2) concise native Obsidian `mermaid` diagrams** (`2–7` word nodes, TD/LR orientation, structural intuition beyond prose) with 3-way non-redundant context/caption/interpretation and verified source attribution, or follows the 5-step fallback honestly | Any standalone `.svg`/`.svgz`, inline SVG, SVG data URI, remote SVG, SVG-to-PNG conversion, locally generated plots/PNGs, AI image generation, ASCII graphs, broken/placeholder embeds, Mandatory Eligibility Gate failure (wrong concept/abstraction stage, unreadable labels), misleading custom-data claims, watermarked stock previews, stripped copyright/watermarks, or fabricated image-inspection claims |
| **Examples & Independent Application (`7%`)** | Progressive/continuous worked traces (multi-round + unseen inference where iterative, fading scaffolding where warranted) and prediction/diagnosis/transfer checks | Single-round incomplete trace, trivial numeric substitution, or exercises requiring untaught knowledge |
| **Writing Tone & Continuity (`5%`)** | University-textbook prose with natural pauses, chapter continuity, and clear causal transitions | Compressed research-paper shorthand, multi-step dense sentences, robotic meta-headings, internal-template leakage, or disconnected sections |
| **Formatting & Reading Experience (`5%`)** | Native Obsidian H1–H4 headings, semantic callouts (`[!info]`..`[!abstract]-`), 3 progressive disclosure layers, spacing, and compact tables cleanly applied | Broken callouts/tables, oversized collapsed blocks, wide formula-stuffed cells, fragmented prose, or hidden essential reasoning |
| **Mandatory Integrity Conditions *(Non-overrideable)*** | Honors active `source_policy` permissions, safety boundaries, non-execution rules, domain neutrality (no leaked ML boilerplate in non-ML topics), and epistemic distinctions | Critical correctness, safety, source-integrity, authorization, or essential-prerequisite defects; fabricated assets/citations; or script generation — **fails acceptance regardless of numerical score** |

## 4. Canonical Phase III 12-Category Quality Rubric

Evaluate editorial, mathematical, visual-coverage, web-image, Mermaid, and responsive presentation quality using these exact weights (totaling `100%`). Every category score requires cited output passages and verifiable evidence.

**Honesty & Scoring-Coverage Rule:** If any category or sub-dimension (such as live Obsidian desktop/mobile responsiveness, light/dark theme readability, or unretrieved external assets) cannot be evaluated in the current environment, mark it `unverified`, never assign an unsupported full score, and **never silently redistribute unverified weights to inflate the final score**—always report `scoring_coverage` alongside the evaluated score. The intended aspirational target is **$\ge 95/100$** across fully evaluated categories.

| Category | Weight | Observable Evidence Standard |
|---|---:|---|
| **Paragraph readability** | 9% | Concise visually informative opening, one primary teaching move per paragraph, coherent 30–80 word flow, clean historical & limitation structure |
| **Language and typography** | 7% | Calm textbook voice, split multi-claim sentences, zero repetitive `"Notice..."`/`"Crucially..."` transitions, consistent label punctuation, semantic bold/code/math |
| **Whitespace and source quality** | 7% | Single blank lines around all blocks, clean `>` callout interior spacing, restrained dividers, contextual wrapping, UTF-8/LF source hygiene |
| **Heading hierarchy and navigation** | 7% | Single H1, concise 2–5 word Title Case headings, consistent document-level numbering (with documented exceptions), promoted `H3` evaluation/variant/limitation subsections, valid TOC & links |
| **Mathematical presentation** | 14% | Dedicated `$$` lines, promoted definitions, vertical `aligned` derivations with per-row width control, split model/regularization formulas, consistent numerical precision (`\approx`), separate-row global notation |
| **Web image relevance and quality** | 12% | Passes 9-point eligibility gate & **8-criterion pedagogical rubric**: exact learning-objective & abstraction-level fit (no multiclass/prestige clutter in beginner intros), passes Explanatory-Burden Test, verified `PNG`/`JPEG`/`JPG`/`WebP` signature from clearest open-web source (not limited to Wikipedia; zero SVG/local plots), crisp labels, valid source attribution |
| **Mermaid quality** | 10% | Broadly supported syntax, balanced fences, concise `2–7` word node labels, mobile-friendly `TD`/compact `LR` orientation, accurate loops, multi-input fan-in & separated paths, adds structural intuition beyond prose, theme-safe styling |
| **Visual coverage and integration** | 10% | Visual-first per-section coverage across inherently visual chapters, 3-way non-redundant context/caption/interpretation, adjacent placement, honest provenance (no fake custom-data claims) |
| **Worked-example presentation** | 8% | Adaptive complexity-matched structures, zero duplicated parameters, detailed first representative transitions, compact iteration & final summary tables, separated unseen inference |
| **Tables and callouts** | 6% | Compact comparison tables separated from math objectives, tabulated datasets, structured warnings, visible objective-required proofs, flat checkpoints |
| **Revision experience** | 5% | Concise Mermaid/structured Mental Model closing (no single-paragraph or bullet-wall overload; zero untaught summary jargon) enabling fast recall |
| **Responsive readability** | 5% | Clean narrow-screen equation/table/Mermaid/image/callout behavior across `360`–`1200` px & light/dark themes *(mark `unverified` unless live rendered)* |
| **Total** | **100%** | Weighted sum across verified categories + explicit `scoring_coverage`; Mandatory Rejection Conditions override any score |

### Mandatory Rejection Conditions (Non-Overrideable)
A note **must not** receive unconditional acceptance—regardless of numerical score—if it contains: (1) a prohibited standalone `.svg`/`.svgz`, inline SVG, SVG URI, remote SVG, or SVG-to-PNG conversion; (2) a prohibited locally generated plot/PNG or AI-generated image; (3) a broken image reference or unverified placeholder; (4) fabricated visual provenance, watermarked stock previews, or stripped copyright/watermarks; (5) an invalid or misleading essential Mermaid diagram; (6) an important mathematical or numerical precision error; (7) a misleading claim that a generic web image depicts specific custom example data; (8) significant essential content loss or hidden declared-objective proofs; or (9) unsupported rendering validation claims.

### Editorial Score Interpretation

| Score | Interpretation |
|---:|---|
| `95–100` | Exceptional editorial quality (requires strong evidence across all applicable dimensions) |
| `90–94` | Excellent |
| `80–89` | Strong, with refinement needed |
| `70–79` | Acceptable draft |
| `60–69` | Significant revision required |
| `< 60` | Poor presentation quality |

## 5. Multi-Domain 12-Dimension Acceptance Rubric (Normalized to 100)

When running holistic or cross-domain audits (mathematics, programming/CS, AI/ML, deep learning, physics, ECE, cybersecurity), score each applicable dimension `0–10` (all weighted equally, normalized cleanly to `/100 = (sum of applicable scores) / (10 * count) * 100`):

1. **Visual quality** (spacing, typography, hierarchy, table compactness, callout restraint, responsive rendering)
2. **Mathematical formatting** (clean LaTeX, aligned intermediate steps, `<= 55` char rows, consistent `\approx` rounding)
3. **Image selection** (exclusively verified open-web `PNG`/`JPEG`/`WebP` + valid Mermaid; zero SVGs/local plots; clarity & level match)
4. **Teaching around images** (pre-figure orientation, non-redundant caption, label-to-math/code walkthrough, observation prompt)
5. **Teaching flow** (prerequisite order, concrete-first progression, zero forward references)
6. **Beginner friendliness** (concept before jargon, unpacked notation, smooth difficulty ramp)
7. **Tone** (calm human teacher voice, concise clarity, zero banned filler or robotic templates)
8. **Domain adaptability** (practical vs. theoretical balance matches the topic's genuine learning demand)
9. **Practical learning** (recognition cues, 3-tier worked problems / verified code + debugging, alternative methods, edge cases)
10. **Technical accuracy** (zero math/code/scientific/factual errors; verified tool execution outputs when run) — **floor `>= 9.5/10`**
11. **Retention and revision** (memory hooks, valid shortcuts + boundaries, active recall checks, scannable cheat-sheet summary)
12. **Content efficiency** (high learning-per-minute density; prunes non-essential bloat without dropping prerequisites)

**Strict Acceptance Floor:** Overall `>= 90/100`, every applicable dimension `>= 8.5/10`, `Technical accuracy >= 9.5/10`, `0` Critical or High defects, and `0` prohibited SVG/local-plot violations.
