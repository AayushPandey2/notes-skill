# Shared Authoring, Editorial & Formatting Contract (`FMT-001`)

## Purpose & Canonical Scope

Single authoritative specification for document architecture, heading hierarchy, semantic paragraph construction, prose voice, whitespace hygiene, visual hierarchy, Obsidian callout design, table engineering, typography, list continuity, rendering layers, redundancy economy, and Obsidian/Markdown integrity across all Scriptorium outputs.

- **Generalization across disciplines:** Apply every rule across mathematics, machine learning, AI, physics, chemistry, computer science, programming, data science, engineering, statistics, and humanities—never hardcode ML templates or examples onto unrelated fields.
- **Preserve educational depth:** Never remove derivations, mathematical steps, prerequisites, qualifications, or worked examples merely to shorten a note or make it look neat.
- **Avoid mechanical uniformity:** Adapt structure to conceptual complexity (a simple definition may take one focused paragraph; a theorem may span intuition, formal statement, notation, proof, examples, and limits).
- **Content-first design:** Every formatting choice must improve comprehension, navigation, mathematical readability, relationship clarity, revision, accessibility, or maintainability—and reduce cognitive load. Remove decorative formatting that serves no educational purpose.

## Activation Trigger

Apply to every newly authored note and revised passage. Follow the [direct-authoring pipeline](runtime_pipeline.md) and the [root authoring rule](../SKILL.md#scriptorium). Keep non-executed educational code examples inside Markdown fences when they serve the lesson.

## Metadata

Use the [properties policy](../docs/properties/properties-policy.md) for line-1 YAML frontmatter, naming, and update preservation. Use the [tag taxonomy](../docs/properties/tag-taxonomy.md) for newly created managed tags. Preserve existing custom user properties on revisions.

## 1. Document Architecture, Heading Hierarchy & Navigation

### Adaptive Document Architecture
Substantive theory notes may weave whichever of these elements serve the topic without forcing empty sections or template boilerplate:
1. Document title (`H1`)
2. Concise plain-language topic introduction and motivating scenario
3. Difficulty and local prerequisite orientation (only alongside actual local teaching; never dump YAML `difficulty` verbatim)
4. Observable `## Learning Objectives`
5. Clickable Table of Contents (omit on short single notes, narrow problem sets, and compact `M3` / `atomic-card` / `M6` artifacts)
6. Main conceptual sections and supporting subsections
7. Worked examples under descriptive headings
8. Visible concept checkpoints
9. Practical interpretation and applications
10. Limitations, edge cases, and common misconceptions
11. Concise **Mental Model** summary
12. Trailing **Notation Reference** (only where quantitative breadth warrants one, supplementing local symbol definitions)
13. Primary **References** and verified related links

### Mandatory Heading Hierarchy & Quality
- **Single H1 & clean nesting:** Use exactly one document-level `H1` title, `H2` for major topics, `H3` for independent subtopics, and `H4` only when meaningful additional hierarchy is required. Never skip heading levels (`H2` $\to$ `H4`), use bold text as a substitute for a major section heading (`**3. Sigmoid Function**`), add headings purely for decoration, repeat near-identical headings, or nest past `H4` (`5.2.1` deep manual numbering). Never use `01 - ` filename prefixes inside note headings on standalone notes.
- **Concise, scannable titles:** Avoid overloaded compound headings listing multiple concepts joined by commas or conjunctions (split `"## Objective Construction: Maximum Likelihood and Cross-Entropy and Optimization"` into `"## Loss Function"` with `### Maximum Likelihood`, `### Binary Cross-Entropy`, and `### Optimization`). Name worked examples descriptively (`### Worked Example — Computing a Probability`, never bare repeated `### Example`).
- **Consistent capitalization:** Use consistent **Title Case** across major `H1`–`H3` headings within a note (retaining exact capitalization of technical identifiers, proper names, and abbreviations such as `NumPy`, `ROC-AUC`, `API`, `k-NN`, or `TCP/IP`). Do not arbitrarily switch between sentence case and Title Case across sibling headings.
- **Optional section numbering:** When numbering improves navigation on long chapters, align parent-child numbers (`## 3. Sigmoid Function` $\to$ `### 3.1 Definition`, `### 3.2 Derivative`), keep numbers synchronized after structural edits, avoid duplicate numbers, and omit numbers on short auxiliary blocks or unnumbered single-concept notes.

### Table of Contents Integrity
When included, keep the Table of Contents concise, nested proportionally for complex chapters, and synchronized to final saved headings (`- [[#3. Sigmoid Function|3. Sigmoid Function]]` or `- [[#3.1 Definition|Definition]]`). Validate that every TOC entry and intra-note `[label](#anchor)` / `[[#Heading]]` target resolves to an actual heading before final delivery.

## 2. Semantic Paragraph Construction & Prose Voice

### Paragraph Boundaries & Density
Every paragraph must perform one primary teaching move (**Context**, **Definition**, **Intuition**, **Mechanism**, **Mathematical Explanation**, **Example**, **Interpretation**, **Consequence**, **Limitation**, **Qualification**, or **Transition**). Separate distinct moves into separate paragraphs rather than compressing context, outcomes, learning objective, and formal definition into one wall of text.
- **Flexible density heuristics:** Aim for approximately 30–80 words (2–4 sentences) per explanatory paragraph. Short definitions may use one sentence; complex derivations or coherent arguments may run longer when splitting would break coherence. Never split mechanically at arbitrary word counts, and never overcorrect into one-sentence fragmentation or artificial bullet dumps.

### Voice, Sentence Clarity & Banned Filler
Write in the calm, precise voice of an expert technical educator and textbook editor:
- **Split overloaded chains:** When one sentence stacks three or more independent claims (`which..., allowing..., which can subsequently...`), separate them into clear cause-and-effect sentences.
- **Preserve precise terminology:** Introduce the technical term, define it clearly, explain its intuition, and demonstrate its use—never replace exact concepts with vague beginner substitutes.
- **Ban filler & dramatic phrasing:** Omit generic hooks, unnecessary rhetorical questions, compulsory analogies, dramatic exaggeration (*"fatal flaw"*, *"catastrophic failure"*, *"revolutionary breakthrough"*), and scripted transitional filler (*"It is important to note that..."*, *"Before we delve into..."*, *"Let us now understand..."*, *"As we can clearly see..."*, *"Notice how remarkably..."*, *"In the fascinating world of..."*, *"It is worth mentioning that..."*, *"Now that we have understood..."*, *"In simple words"*, *"Imagine that"*, `"Inspect Figure..."`, `"Pause here"`).

## 3. Canonical Markdown Spacing, Newlines & Source Hygiene

### Block-Level Separation & Newline Semantics
Distinguish source line breaks, soft line breaks (rendered as spaces), explicit two-space hard line breaks (`  `), paragraph boundaries (blank line), and renderer-controlled spacing. Always place a single blank line between:
- Headings and following paragraphs or subsections
- Consecutive paragraphs
- Introductory prose and lists, display equations (`$$...$$`), tables, code fences, callouts, or figures
- Display equations, code fences, tables, callouts, and figures and the following explanation

### Lists, Callouts, Dividers & Source Hygiene
- **Compact simple lists:** Keep short, parallel list items compact without inflating vertical gaps between every bullet; separate multi-paragraph list items cleanly with matching list indentation.
- **Callout interior spacing:** Leave a blank line before and after every callout, and quote **every** interior blank line with `>` so blockquotes never terminate prematurely.
- **Divider restraint:** Use `---` horizontal rules strictly at major structural breaks (never after every paragraph, equation, or subsection).
- **No stacked blank lines:** Never insert two or more consecutive blank lines outside fenced code blocks as a layout hack.
- **File & line hygiene:** Enforce valid UTF-8 encoding, consistent LF line endings, zero unintended tab characters outside tab-sensitive code fences, zero accidental trailing whitespace (while preserving intentional two-space Markdown hard breaks in prose and syntax-sensitive code indentation), valid fence nesting (e.g., four-backtick outer fences around Markdown examples containing triple backticks), and a single final newline at EOF.
- **Maintainable source line width:** Target 100–120 characters for ordinary prose lines wrapped semantically at sentence or phrase boundaries when practical, without ever breaking LaTeX commands, URLs, inline code, Markdown tables, wikilinks, or indentation-sensitive blocks.

## 4. Visual Hierarchy, Progressive Disclosure & Callout Design System

Establish immediate visual distinction between primary concepts, formal definitions, supporting explanations, governing formulas, worked examples, warnings, optional advanced proofs, and revision takeaways using **Three-Layer Progressive Disclosure** ([math_gates.md](math_gates.md)) in native Obsidian Markdown without Dataview, Templater, custom JS, or color-only cues:
- **Layer 1 (Visible main path):** Motivation, essential prerequisites, core definitions, mechanisms, verified visuals, governing equations, central worked examples, interpretations, assumptions, and limits—completely readable with all `-` folds collapsed.
- **Layer 2 (Collapsed `-` depth):** Optional extended derivations, formal proofs, optional prerequisite refreshers, alternate intuition, extra examples, and failure deep dives.
- **Layer 3 (Active learning):** Visible checkpoints and exercises paired with collapsed `-` hints and solutions.

### Callout Semantics, Size Limits & Anti-Nesting
Callouts are selective semantic emphasis blocks, **not** containers for ordinary prose or full multi-stage worked examples:

| Callout | Educational Purpose | Default State | Size & Usage Rule |
|---|---|---|---|
| `[!info]` | Concise key definition or attribution | Visible | Short focused block only |
| `[!important]` | Essential governing invariant or result | Visible | Concise takeaway |
| `[!warning]` | Critical misconception, assumption, or failure limit | Visible | Place locally beside concept |
| `[!example]` | Short focused demonstration ($\le 20$ lines) | `+` or `-` | **Never** wrap whole multi-stage worked examples |
| `[!example]- Derivation: ...` | Optional step-by-step algebra | Collapsed | Keep milestones visible outside |
| `[!example]- Proof: ...` | Optional formal proof | Collapsed | Keep theorem & intuition visible |
| `[!note]` / `[!note]-` | Supplementary explanation / prerequisite / extension | Visible or `-` | Concise supplementary note |
| `[!tip]-` | Useful practical technique or alternate intuition | Collapsed | Short focused guidance |
| `[!question]` | Active-recall checkpoint | Visible | Or flat `### Concept Checkpoint` |
| `[!hint]-` | Optional checkpoint guidance | Collapsed | Avoid 3-level deep nesting |
| `[!success]-` | Verified answer or worked solution | Collapsed | Only mark verified when checked |
| `[!failure]-` | Detailed failure mode analysis | Collapsed | Focused diagnostic case |
| `[!abstract]-` | Optional revision material | Collapsed | Concise cues only |

- **Worked examples belong under headings:** Present substantial worked examples (setup, given, find, multi-step calculations, result, interpretation) under ordinary headings (`### Worked Example — <Title>`) rather than inside giant colored callout boxes.
- **Avoid deep callout nesting:** Do not nest `[!question]` $\to$ `> > [!hint]-` $\to$ `> > > [!success]-` (three-level nesting crushes reading width and breaks math on narrow screens). Prefer flat checkpoints (`### Concept Checkpoint` followed by visible prompt prose, `> [!hint]- Hint`, and `> [!success]- Solution`) or at most single-level `> > [!success]-` where clearly readable.
- **Callout density & titles:** Never stack consecutive colored callouts across every subsection; give every callout a specific purpose-driven title (never *"Important information"*, *"Deep dive"*, or *"Understand this formula step by step"*).

## 5. Table Design, Lists & Semantic Typography

### Table Engineering & Alignment
Use tables strictly for concise comparisons, notation blocks, parameter summaries, numerical values, and compact structured references—never as containers for multi-sentence essays or multiline derivations:
- **Compactness & alternatives:** Keep tables to 3–5 concise columns and short cells; when information grows dense, use a compact overview table followed by dedicated subsections, multiple smaller tables, or structured prose.
- **Column alignment:** Left-align text (`---` or `:---`), right-align numeric columns (`---:`), and center (`:---:`) only short categorical indicators when helpful—never center all columns indiscriminately.
- **Math inside tables:** Keep table math short and single-line (using `\lvert`, `\lVert`, `\mid`, `\det` per [math_gates.md](math_gates.md) so raw pipes never split cells). Move derivations, wide matrices, and multiline equations into standalone display blocks.
- **Validity, captions & narrow screens:** Verify valid header separators, uniform column counts, escaped literal `\|`, and no accidental stray pipe rows. Add descriptive italic or bold table captions for substantial reference/comparison/experimental tables (skip captions on trivial 2–3 row tables). Ensure wide tabular data scrolls cleanly rather than clipping or wrapping into unreadable 1-word columns.

### Typography, Capitalization & Accessibility
- **Bold & italics:** Bold only the first meaningful introduction of a key term, short semantic labels, critical distinctions, or essential warnings—never bold whole paragraphs or fill sentences with competing bold words. Use italics lightly for captions, publication titles, and restrained emphasis (never long italicized prose blocks).
- **Inline code vs. math:** Reserve backticks strictly for genuine code identifiers, functions, classes, methods, CLI commands, file paths, API arguments, and literal programming values (`StandardScaler`, `predict_proba()`, `learning_rate`, `float64`). Format mathematical variables and expressions in LaTeX (`$x_i$`, `$\eta$`), never backticks.
- **Terminology capitalization & punctuation:** Preserve official spellings (`NumPy`, `PyTorch`, `TensorFlow`, `scikit-learn`, `ROC-AUC`) and lowercase ordinary technical concepts in running prose (`gradient descent`, `cross-entropy`, `maximum likelihood estimation`). Avoid stuffing long secondary explanations inside parentheses (split into separate sentences) and avoid excessive em dashes, semicolons, multiple colons, or decorative emojis.
- **Non-color accessibility:** Never communicate warnings, categories, or distinctions solely through color or decorative Unicode symbols; every warning and contrast must remain clear in light mode, dark mode, high-contrast themes, and grayscale.

### List Selection & Continuity
- Use **ordered lists** strictly for sequential procedures or staged steps, **unordered lists** for parallel non-sequential items, and **prose** for continuous reasoning.
- **Never hide major subsections inside lists:** If a list item accumulates multiple paragraphs, equations, figures, and interpretations, promote each item to an `H3` subsection.
- **Preserve list continuity:** Indent continuation paragraphs, equations, figures, or code blocks consistently under their parent list item, or split into subsections—never interrupt a numbered list with unindented top-level blocks and resume numbering afterward.

## 6. Rendering Layers, Responsiveness, Theme Neutrality & Optional CSS

Treat formatting quality across **seven distinct verification layers**, and report honestly which layers were checked:
1. Markdown source quality (`UTF-8`, LF, spacing, wrapping)
2. Markdown syntax correctness (YAML, headings, fences, tables, callouts, links)
3. Mathematical syntax & static environment balance
4. Target renderer behavior (Obsidian-native wikilinks, embeds, callouts)
5. Theme presentation (light, dark, high-contrast, custom themes)
6. Desktop readability
7. Mobile / narrow-pane readability

- **Alignment & reading width:** Keep prose and headings left-aligned (never fully justified or manually spaced with repeated spaces/tabs/invisible characters). Avoid excessively narrow nested containers or deep list indentation that crushes reading width.
- **Mobile narrow-screen checks:** Inspect long equations, nested callouts, wide tables, matrices, code blocks, long links, image dimensions, captions, and wrapped headings for horizontal overflow or clipping. Allow intentional horizontal scrolling for genuinely wide tables/matrices rather than clipping content.
- **Optional CSS policy:** Generated notes must remain completely readable in plain Obsidian (light and dark) with **zero custom CSS**. If optional CSS is ever documented for a user's vault, keep it optional, narrowly scoped via a note `cssclasses` selector (never globally overriding unrelated notes), theme-variable-aware across light/dark modes, clearly documented, and never used as a substitute for valid Markdown structure.

## 7. Redundancy Economy, Evidence, Cohesion & Obsidian Integrity

- **Content economy & anti-boilerplate:** Audit and eliminate duplicated definitions, duplicated formula explanations, figure captions repeated verbatim in the next paragraph, mechanical per-section recaps, empty headings, and template placeholders—while preserving intentional retrieval repetition where it reinforces memory.
- **Mathematics & visuals:** Follow [math_gates.md](math_gates.md) (`MATH-001`—vertical `aligned` derivations, no horizontal chains, separated governing equations, 8-part worked examples, no `==highlight==`, `\color{...}`, raw HTML spans, or equation code fences) and web-only [representations.md](../docs/procedures/authoring/representations.md) (`VIS-001`—never generate images/plots/SVG/Mermaid/ASCII; separate concise caption, adjacent prose interpretation, and ordinary-Markdown attribution).
- **Obsidian integrity:** Validate YAML frontmatter ([properties-policy.md](../docs/properties/properties-policy.md)), wikilinks and heading anchors ([revision-and-linking.md](../docs/procedures/updating/revision-and-linking.md)—never emit dead wikilinks to nonexistent notes), balanced code fences, balanced LaTeX delimiters/braces, and exact local asset paths.
- **Evidence:** Read supporting passages before citing; attach locators (`page`, `section`, `timestamp`) near claims; never cite bare root-domain homepages (`[UNVERIFIED]` when no deep link exists); separate observed source statements, inference, expected behavior, and observed execution. Independent non-strict notes include a concise **References** section citing primary authoritative sources.
- **Anti-template leakage & calm prose:** Keep internal planning, quality rubrics, and audit jargon invisible (*"fixture"*, *"canonical example"*, *"artifact"*, *"acceptance criteria"*, *"verification gate"*, *"epistemic boundary"*, *"mechanism reconstruction"*, *"conceptual inflection point"*, *"representation correspondence"*, *"operational phase"*, *"intellectual dependency"*, *"original audit"*) and ban robotic meta-headings (*"Computational Purpose"*, *"Taxonomic Lineage"*, *"Parameter Synthesis"*, *"Operational Mechanism Reconstruction"*, *"Epistemic Boundaries"*, *"Source-Preserving Educational Reconstruction"*, *"Comparative Realization Analysis"*).
- **Validation:** Review generated notes manually against [verification-checklist.md](../docs/procedures/review/verification-checklist.md) (`F01`–`F20` structural checks, `E01`–`E20` editorial review heuristics via [educational-editor.md](../docs/procedures/review/educational-editor.md), and the 11-criterion editorial rubric in [theory-rubric.md](../docs/procedures/review/theory-rubric.md)), distinguishing static syntax inspection from live Obsidian UI rendering.
