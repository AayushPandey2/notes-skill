# Cognitive Load, Editorial Review Pass & Quality Heuristics (`EDIT-001`)

## Purpose

Review substantive notes from the **reader's perspective** under [authoring_rules.md](../../../core/authoring_rules.md) (`FMT-001`) and [math_gates.md](../../../core/math_gates.md) (`MATH-001`) so prose is clear, well-paced, mathematically readable, and accessible across desktop and mobile without plugins—strictly honoring the **Educational & Mathematical Depth Preservation Contract** in [theory_quality_contract.md](../../../core/theory_quality_contract.md) (never trimming unique educational information, consequential derivation steps, intermediate transformations, or formula explanations merely for length).

## 1. Editorial Pass Responsibilities (`AUTHOR-5` / `AUTHOR-7`)

Inspect and refine every substantive draft across these editorial dimensions while preserving full mathematical and conceptual meaning:
- **Structure & headings:** Adaptive document architecture, consistent Title Case capitalization, optional parent-child numbering accuracy, concise non-compound headings, and TOC alignment.
- **Paragraphs & prose:** Semantic paragraph boundaries (30–80 word / 2–4 sentence flexible heuristic; no 1-sentence fragmentation), clear sentence splitting, calm textbook voice, and elimination of banned AI/transitional filler.
- **Whitespace & typography:** Block-level blank-line separation, source hygiene, semantic bold/italic/inline-code usage, official capitalization, and restrained punctuation.
- **Mathematics & worked examples:** Vertical `aligned` derivations (no horizontal `\implies` chains), separated independent equations, compact local `Where:` notation, heading-framed 8-part worked examples (`### Worked Example — <Title>`), and narrow-screen overflow avoidance.
- **Callouts, tables, lists & visuals:** Short focused callouts (no multi-stage worked examples or 3-level nested boxes), compact right-aligned numeric tables, continuous lists (no subsections buried inside list items), adjacent visual placement, concise captions distinct from prose interpretations, and mobile readability.

## 2. Editorial Heuristic Signals (`E01`–`E20`)

Treat `E01`–`E20` as **configurable review triggers**, never unconditional auto-rejection rules (for example, a coherent complex explanation or genuinely wide matrix may be warranted):

| ID | Review Trigger | Targeted Editorial Repair |
|---|---|---|
| `E01` | Excessively long paragraphs | Split at semantic task boundary (context, definition, intuition, math, interpretation) |
| `E02` | Excessively long prose sentences | Split multi-claim chained sentences into clear cause-and-effect steps |
| `E03` | Overloaded or compound headings | Split comma/conjunction topic lists into focused `H2`/`H3` subheadings |
| `E04` | Dense mathematical expressions | Convert horizontal chains to `aligned` blocks; separate `\qquad`-joined formulas |
| `E05` | Oversized callouts | Move multi-step worked examples or whole subsections out to ordinary `###` headings |
| `E06` | Excessive callout nesting | Flatten 3-level nested callouts into `### Concept Checkpoint` + `> [!hint]-` + `> [!success]-` |
| `E07` | Excessive callout density | Restore connected prose dominance; remove stacked decorative callouts |
| `E08` | Overloaded tables | Condense cells, split wide tables, or move derivations out to display equations |
| `E09` | Excessive bold formatting | Bold terms only on first definition or critical semantic labels |
| `E10` | Unnecessary parentheses | Promote lengthy parenthetical qualifications into standalone sentences |
| `E11` | Repetitive transitional language | Cut *"It is important to note that"*, *"Let us now understand"*, *"Imagine that"*, and dramatic clichés |
| `E12` | Excessive section fragmentation | Merge consecutive 1-sentence micro-paragraphs and remove excessive `---` dividers |
| `E13` | Redundant captions | Keep figure captions to 1 concise identifying sentence; move explanation to adjacent prose |
| `E14` | Repeated explanations | Merge duplicated definitions/paragraphs into one canonical home while retaining helpful retrieval cues |
| `E15` | Major concepts hidden inside lists | Promote multi-paragraph/equation list items into dedicated `H3` subsections |
| `E16` | Undefined mathematical symbols | Define newly introduced symbols locally at first use or in a compact `Where:` block |
| `E17` | Missing conceptual transitions | Introduce equations and visuals in prose before displaying them; connect adjacent chapters |
| `E18` | Inconsistent terminology | Standardize official casing (`NumPy`, `PyTorch`, `scikit-learn`) and consistent notation |
| `E19` | Poorly positioned visuals | Place visuals beside the matching explanation; eliminate trailing galleries |
| `E20` | Missing educational interpretation | Follow worked calculations and figures with clear physical, geometric, or domain interpretation |

## 3. Productive Repetition, Continuity & Reader Diagnostics

- **Distinguish productive vs. redundant repetition:** Merge verbatim repeated definitions, duplicated caption/prose explanations, and empty template boilerplate; preserve deliberate brief retrieval cues and cross-context comparisons that reinforce memory.
- **Paragraph Contribution Test:** Every substantive paragraph must serve a clear teaching move (**Context, Definition, Intuition, Mechanism, Justification, Example, Interpretation, Qualification, Transition, or Synthesis**). Tighten or cut decorative throat-clearing.
- **Negative writing diagnostics & continuity check:** Read the note end-to-end with collapsed (`-`) folds closed first, then expanded. Verify conceptual continuity across sections, fix *formula/definition dumping, premature abstraction, internal-template leakage, unedited verification residue,* and propagate any repaired value across all dependent equations, tables, captions, and companions.
