# Cognitive Load, Editorial Review Pass & Quality Heuristics (`EDIT-001`)

## Purpose

Review substantive notes from the **reader's perspective** under [authoring_rules.md](../../../core/authoring_rules.md) (`FMT-001`), [math_gates.md](../../../core/math_gates.md) (`MATH-001`), and [representations.md](../authoring/representations.md) (`VIS-001`) so prose is clear, well-paced, mathematically readable, visually intelligent, and accessible across desktop and mobile without plugins—strictly honoring the **Educational & Mathematical Depth Preservation Contract** in [theory_quality_contract.md](../../../core/theory_quality_contract.md) (never trimming unique educational information, consequential derivation steps, intermediate transformations, or formula explanations merely for length).

## 1. Editorial Pass Responsibilities (`AUTHOR-5` / `AUTHOR-7`)

Inspect and refine every substantive draft across these editorial dimensions while preserving full mathematical and conceptual meaning:
- **Structure, openings & headings:** Structured five-beat openings without dense walls of prose, multi-concept historical subsections with truth/data tables, consistent Title Case capitalization, consistent document-level numbering (with documented auxiliary exceptions), concise 2–5 word non-compound headings, and TOC alignment.
- **Paragraphs & prose:** Semantic paragraph boundaries (30–80 word / 2–4 sentence flexible heuristic; no 1-sentence fragmentation), clear sentence splitting, calm textbook voice, consistent semantic label punctuation, and elimination of banned filler and repetitive `"Notice..."`/`"Crucially..."` transitions.
- **Whitespace & typography:** Block-level blank-line separation, quoted `>` interior spacing in callouts, source hygiene, semantic bold/italic/inline-code usage, official capitalization, and restrained parentheses.
- **Mathematics & adaptive worked examples:** Dedicated `$$` delimiter lines, vertical `aligned` derivations and inequality chains, separated independent formulas vs. vertically grouped coupled updates, promoted primary definitions, equation-width analysis, adaptive complexity-matched worked examples (`### Worked Example — <Title>`) with zero parameter duplication, and compact iteration-level state/epoch summaries.
- **Callouts, tables, lists & visuals:** Short focused callouts (no multi-stage worked examples, dense multi-idea warnings, 3-level nested boxes, or collapsed learning-objective proofs), compact comparison tables with detailed objectives below, structured dataset tables, separate-row global Notation Reference tables, continuous lists (promoting substantive variants & dense limitations to `H3` subsections), topic-adaptive Mental Model closings, zero-execution visual consistency (matching prose notation), concise captions distinct from interpretation, and 8-layer rendering honesty.

## 2. Editorial Heuristic Signals (`E01`–`E28`)

Treat `E01`–`E28` as **contextual review triggers**, never unconditional auto-rejection rules (apply the False-Positive Guardrails in Section 4 before rewriting):

| ID | Review Trigger | Targeted Editorial Repair |
|---|---|---|
| `E01` | Overloaded opening or excessively long paragraphs | Organize openings across problem, inputs, output, idea, trait; split at semantic move boundaries |
| `E02` | Excessively long prose sentences | Split multi-claim chained sentences into clear cause-and-effect steps |
| `E03` | Verbose or overloaded compound headings | Shorten to concise 2–5 word titles or split comma/conjunction topic lists into subheadings |
| `E04` | Wide or dense mathematical expressions | Align derivations/inequalities vertically (`aligned`); split independent formulas; check width signals |
| `E05` | Oversized or multi-idea callouts | Move multi-step worked examples to `###` headings; structure warnings into distinct `>` blocks |
| `E06` | Excessive callout nesting | Flatten 3-level nested callouts into `### Concept Checkpoint` + `> [!hint]-` + `> [!success]-` |
| `E07` | Excessive callout density | Restore connected prose dominance; remove stacked decorative callouts |
| `E08` | Dense comparison or unstructured data tables | Move math objectives below compact overview tables; tabulate multi-row datasets |
| `E09` | Excessive bold formatting | Bold terms only on first definition or critical semantic labels |
| `E10` | Unnecessary parentheses | Promote lengthy parenthetical qualifications into standalone sentences |
| `E11` | Repetitive transitional language | Cut *"It is important to note that"*, *"Imagine that"*, and repeated *"Notice..."* / *"Crucially..."* openers |
| `E12` | Excessive section fragmentation | Merge consecutive 1-sentence micro-paragraphs and remove excessive `---` dividers |
| `E13` | Redundant figure captions | Keep captions to 1 concise identifying sentence; move explanation to adjacent prose |
| `E14` | Repeated explanations | Merge duplicated definitions/paragraphs into one canonical home while retaining helpful retrieval cues |
| `E15` | Substantive variants or dense limitations in lists | Promote multi-paragraph/equation variants and multi-part limitations into dedicated `H3` subsections |
| `E16` | Undefined or merged mathematical symbols | Define symbols locally at first use; give distinct symbols separate rows in global Notation Reference |
| `E17` | Missing conceptual transitions | Introduce equations and visuals in prose before displaying them; connect adjacent chapters |
| `E18` | Inconsistent terminology | Standardize official casing (`NumPy`, `PyTorch`, `scikit-learn`) and consistent notation |
| `E19` | Poorly positioned visuals | Place visuals beside the matching explanation; eliminate trailing galleries |
| `E20` | Missing educational interpretation | Follow worked calculations and figures with clear physical, geometric, or domain interpretation |
| `E21` | Repeated example metadata | State parameters, datasets, and targets once instead of duplicating across title, Given, and setup |
| `E22` | Major definitions embedded in long prose | Promote primary definitions, losses, theorems, and update rules to standalone display blocks |
| `E23` | Learning-objective proofs hidden in folds | Keep declared-objective proofs visible (`Theorem` $\to$ `Proof Strategy` $\to$ `Proof` / outline + detail) |
| `E24` | Inconsistent semantic label punctuation | Standardize `**Label:**` inline and bare `**Standalone Label**` across the entire note |
| `E25` | Mechanical repetitive template structure | Adapt worked-example layout to complexity & type rather than forcing identical labels everywhere |
| `E26` | Missing iteration-level or final state summaries | Add compact state-trace and convergence summary tables after detailing first representative steps |
| `E27` | Text-heavy single-paragraph mental model | Restructure closing summary using the topic-adaptive Mental Model layout |
| `E28` | Notation mismatch or missing visual support | Align diagram labels to prose symbols; add deterministic `.svg` or `mermaid` for inherently visual concepts |

## 3. Productive Repetition, Continuity & Reader Diagnostics

- **Distinguish productive vs. redundant repetition:** Merge verbatim repeated definitions, duplicated caption/prose explanations, duplicated worked-example inputs, and empty template boilerplate; preserve deliberate brief retrieval cues and cross-context comparisons that reinforce memory.
- **Paragraph Contribution Test:** Every substantive paragraph must serve a clear teaching move (**Context, Definition, Intuition, Mechanism, Justification, Example, Interpretation, Qualification, Transition, or Synthesis**). Tighten or cut decorative throat-clearing.
- **Negative writing diagnostics & continuity check:** Read the note end-to-end with collapsed (`-`) folds closed first, then expanded. Verify conceptual continuity across sections, fix *formula/definition dumping, premature abstraction, internal-template leakage, unedited verification residue,* and propagate any repaired value across all dependent equations, tables, captions, diagrams, and companions.

## 4. False-Positive Protection Guardrails

Do **not** blindly trigger rewrites or reject drafts for legitimate structures that serve clarity and rigor:
1. Legitimately long, coherent technical paragraphs carrying one unified argument.
2. Genuinely wide matrices or tensors that cannot be split without distorting mathematical meaning.
3. Appropriately coupled short equations grouped together on one display line.
4. Compact mathematical definitions or short inline identities where display promotion adds bloat.
5. Valid, consistent single-line display math where permitted by `MATH-001`.
6. Valid nested lists whose items are genuinely brief parallel sub-points rather than hidden chapters.
7. Useful multi-column reference or comparison tables that remain scannable with intentional horizontal scroll.
8. Correct, authoritative external educational diagrams retained with concise notation mapping.
9. Concise notes or definitions that genuinely require zero visuals.
10. Optional advanced proofs collapsed inside `[!example]- Proof:` when outside the declared learning objectives.
11. Documented heading-numbering exceptions (unnumbered `Learning Objectives`, `Worked Example — ...`, `Concept Checkpoint`, `References`).
12. Productive technical repetition deliberately reinforcing retrieval or cross-topic connections.
13. Intentional two-space (`  `) Markdown hard line breaks in prose.
14. Long URLs and full bibliographic citations that exceed ordinary prose line-wrapping targets.
