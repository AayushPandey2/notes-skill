# Cognitive Load, Editorial Review Pass & Quality Heuristics (`EDIT-001`)

## Purpose

Review substantive notes from the **reader's perspective** under [authoring_rules.md](../../../core/authoring_rules.md) (`FMT-001`), [math_gates.md](../../../core/math_gates.md) (`MATH-001`), and [representations.md](../authoring/representations.md) (`VIS-001`) so prose is clear, well-paced, mathematically readable, visually rich (using verified web raster `PNG`/`JPEG`/`JPG`/`WebP` images and concise native Obsidian `mermaid` diagrams—never standalone SVG), and accessible across desktop and mobile without plugins—strictly honoring the **Educational & Mathematical Depth Preservation Contract** in [theory_quality_contract.md](../../../core/theory_quality_contract.md).

## 1. Editorial Pass Responsibilities (`AUTHOR-5` / `AUTHOR-7`)

Inspect and refine every substantive draft across these editorial dimensions while preserving full mathematical and conceptual meaning:
- **Openings, structure & headings:** Concise visually informative openings (definition, motivation, compact `mermaid` or table overview, distinguishing property) before `Learning Objectives`; multi-concept historical subsections with truth/data tables; consistent Title Case; consistent document-level numbering; concise 2–5 word headings; and TOC alignment.
- **Paragraphs & prose:** Semantic paragraph boundaries (30–80 word / 2–4 sentence flexible heuristic; no 1-sentence fragmentation), clear sentence splitting, calm textbook voice, consistent label punctuation (`**Label:**` vs. bare `**Standalone Label**`), and elimination of banned filler and repetitive `"Notice..."`/`"Crucially..."` transitions.
- **Whitespace & typography:** Block-level blank-line separation, quoted `>` interior spacing in callouts, source hygiene, semantic bold/italic/inline-code usage, official capitalization, and restrained parentheses.
- **Mathematics, precision & worked examples:** Dedicated `$$` delimiter lines, vertical `aligned` derivations with **per-row width control** (staged chain-rule steps), split model/regularization formulas vs. vertically grouped updates, promoted primary definitions, **full-precision numerical consistency** (`\approx` for rounded displays), adaptive deduplicated worked examples (`### Worked Example — <Title>`), compact final iteration summary tables, and **separated unseen-observation inference subsections**.
- **Callouts, tables, lists & visuals:** Short focused callouts (no multi-stage worked examples, dense multi-idea warnings, 3-level nested boxes, or collapsed learning-objective proofs), compact comparison tables separated from math objectives, tabulated datasets, separate-row global Notation Reference tables, promoted `H3` subsections for substantive evaluation pillars, variants, and cleanly structured limitations, Mermaid/structured closing mental models, concise **2–6 word Mermaid node labels** (`VIS-001`), 3-way non-redundant context/caption/interpretation separation, and 8-layer rendering honesty.

## 2. Editorial Heuristic Signals (`E01`–`E28`)

Treat `E01`–`E28` as **contextual review triggers**, never unconditional auto-rejection rules (apply Section 4 False-Positive Guardrails before rewriting; hard visual-media bans live in `V01`–`V14`):

| ID | Review Trigger | Targeted Editorial Repair |
|---|---|---|
| `E01` | Dense opening paragraphs or missing model overview | Open concisely (definition, motivation, compact `mermaid`/table overview, trait) before Learning Objectives |
| `E02` | Excessively long prose sentences | Split multi-claim chained sentences into clear cause-and-effect steps |
| `E03` | Verbose or overloaded compound headings | Shorten to concise 2–5 word titles or split comma/conjunction topic lists into subheadings |
| `E04` | Oversized individual `aligned` rows or horizontal formula packs | Split independent model/regularization formulas; break wide `aligned` rows into staged sub-steps |
| `E05` | Oversized or multi-idea callouts | Move multi-step worked examples to `###` headings; structure warnings into distinct `>` blocks |
| `E06` | Excessive callout nesting | Flatten 3-level nested callouts into `### Concept Checkpoint` + `> [!hint]-` + `> [!success]-` |
| `E07` | Excessive callout density | Restore connected prose dominance; remove stacked decorative callouts |
| `E08` | Dense comparison tables, unstructured data, or compressed evaluation bullets | Move math objectives below compact overview tables; tabulate datasets; promote evaluation topics to `H3` |
| `E09` | Excessive bold formatting | Bold terms only on first definition or critical semantic labels |
| `E10` | Unnecessary parentheses | Promote lengthy parenthetical qualifications into standalone sentences |
| `E11` | Repetitive transitional language | Cut *"It is important to note that"*, *"Imagine that"*, and repeated *"Notice..."* / *"Crucially..."* openers |
| `E12` | Excessive section fragmentation | Merge consecutive 1-sentence micro-paragraphs and remove excessive `---` dividers |
| `E13` | Redundant 3-way captions (intro = caption = interpretation) | Keep pre-figure context purposeful, caption concise (1 sentence), and post-figure text focused on insight |
| `E14` | Repeated explanations | Merge duplicated definitions/paragraphs into one canonical home while retaining helpful retrieval cues |
| `E15` | Substantive variants/evaluations in bullets or overloaded limitation paragraphs | Promote independent variants/evaluation topics to `H3`; structure limitation `H3` blocks cleanly |
| `E16` | Undefined or merged mathematical symbols | Define symbols locally at first use; give distinct symbols separate rows in global Notation Reference |
| `E17` | Missing conceptual transitions | Introduce equations and visuals in prose before displaying them; connect adjacent chapters |
| `E18` | Inconsistent terminology or numerical precision (`=` vs. `\approx`) | Standardize casing (`NumPy`, `PyTorch`, `scikit-learn`); keep full-precision intermediates & consistent rounded decimals |
| `E19` | Poorly positioned or redundant web images / Mermaid diagrams | Place visuals beside matching explanations; cut duplicate diagrams or redundant galleries |
| `E20` | Missing educational interpretation | Follow worked calculations and figures with clear physical, geometric, or domain interpretation |
| `E21` | Repeated example metadata | State parameters, datasets, and targets once instead of duplicating across title, Given, and setup |
| `E22` | Major definitions embedded in long prose | Promote primary definitions, losses, theorems, and update rules to standalone display blocks |
| `E23` | Learning-objective proofs hidden in folds | Keep declared-objective proofs visible (`Theorem` $\to$ `Proof Strategy` $\to$ `Proof` / outline + detail) |
| `E24` | Inconsistent semantic label punctuation | Standardize `**Label:**` inline and bare `**Standalone Label**` across the entire note |
| `E25` | Mechanical repetitive template structure | Adapt layout to complexity & content rather than forcing identical labels/blocks everywhere |
| `E26` | Missing final iteration summaries, final-iteration loss values, or unseen inference in prose | Add compact final iteration summary tables with complete final loss; move unseen inference to `#### Prediction on an Unseen Observation` |
| `E27` | Text-heavy single-paragraph or bullet-wall mental model | Restructure closing algorithm/system summary with concise `mermaid` workflow(s) or structured table |
| `E28` | Visual abstraction-level mismatch, Explanatory-Burden failure, prestige-source bias, verbose Mermaid (`>7` word nodes) / wide LR layout, missing visual coverage, non-comparable change visuals, misleading data claims, or unverified rendering/inspection claims | Enforce Visual Learning Contracts & abstraction-level match (no multiclass/advanced clutter in beginner binary intros), compare 3–5 candidates & inspect actual images (`unavailable_unverified` if unsupported), shorten Mermaid nodes & add structural intuition, label generic plots honestly, and report 8 rendering layers accurately |

## 3. Productive Repetition, Continuity & Reader Diagnostics

- **Distinguish productive vs. redundant repetition:** Merge verbatim repeated definitions, 3-way duplicated caption/prose explanations, duplicated worked-example inputs, and empty template boilerplate; preserve deliberate brief retrieval cues and cross-context comparisons that reinforce memory.
- **Paragraph Contribution Test:** Every substantive paragraph must serve a clear teaching move (**Context, Definition, Intuition, Mechanism, Justification, Example, Interpretation, Qualification, Transition, or Synthesis**). Tighten or cut decorative throat-clearing.
- **Negative writing diagnostics & continuity check:** Read the note end-to-end with collapsed (`-`) folds closed first, then expanded. Verify conceptual continuity across sections, fix *formula/definition dumping, premature abstraction, internal-template leakage, unedited verification residue,* and propagate any repaired value across all dependent equations, tables, captions, diagrams, and companions.

## 4. False-Positive Protection Guardrails

Do **not** blindly trigger rewrites or reject drafts for legitimate structures and permitted content:
1. Verified open-web `PNG`, `JPEG`, `JPG`, or `WebP` raster images from any educational site across the full web (official docs, courses, textbooks, tutorials, papers, GitHub repos, or Wikimedia—including legitimate provider-served raster renditions) with verified source attribution (recording creator/license when stated on the source page).
2. Valid native Obsidian `mermaid` diagrams (including Mermaid's internal SVG rendering in the viewer—provided no standalone `.svg` file is exported).
3. Ordinary prose mentioning SVG or explaining the SVG prohibition.
4. Programming or web-development lessons containing inert, non-rendered SVG code examples when SVG syntax is the actual lesson subject.
5. Unrelated repository branding assets outside generated note packages.
6. Non-visual computational or mathematical scripts/checks producing numerical verification outputs without visual assets.
7. Legitimately long, coherent technical paragraphs carrying one unified argument.
8. Genuinely wide matrices or tensors that cannot be split without distorting mathematical meaning.
9. Appropriately coupled short equations grouped together on one display line.
10. Compact mathematical definitions or valid consistent single-line display math where display promotion adds bloat.
11. Valid nested lists whose items are genuinely brief parallel sub-points, and useful scannable tables with intentional horizontal scroll.
12. Concise notes or definitions that genuinely require zero visuals.
13. Legitimately complex figures when prerequisites are established and the target concept itself demands that complexity, plus optional advanced proofs collapsed inside `[!example]- Proof:` when outside declared objectives and documented heading-numbering exceptions.
14. Intentional two-space (`  `) Markdown hard breaks, productive retrieval repetition, and long URLs or bibliographic citations.
