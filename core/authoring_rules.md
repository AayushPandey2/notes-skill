# Shared Authoring, Editorial & Formatting Contract (`FMT-001`)

## Purpose & Canonical Scope

Single authoritative specification for document architecture, heading hierarchy, semantic paragraph construction, prose voice, whitespace hygiene, visual hierarchy, Obsidian callout design, table engineering, typography, list continuity, rendering layers, redundancy economy, and Obsidian/Markdown integrity across all Scriptorium outputs.

- **Generalization across disciplines:** Apply every rule across mathematics, machine learning, AI, physics, chemistry, computer science, programming, data science, engineering, statistics, and humanities—never hardcode ML templates or examples onto unrelated fields.
- **Preserve educational depth:** Never remove derivations, mathematical steps, prerequisites, qualifications, or worked examples merely to shorten a note or make it look neat.
- **Avoid mechanical uniformity:** Adapt structure to conceptual complexity (a simple definition may take one focused paragraph; a theorem may span intuition, formal statement, notation, proof, examples, and limits).
- **Content-first design:** Every formatting choice must improve comprehension, navigation, mathematical readability, relationship clarity, revision, accessibility, or maintainability—and reduce cognitive load. Remove decorative formatting that serves no educational purpose.

## Activation Trigger

Apply to every newly authored note and revised passage. Follow the [direct-authoring pipeline](runtime_pipeline.md) and the [root authoring rule](../SKILL.md#scriptorium). Keep educational code inside Markdown fences; label standalone programs compiled/executed in an external scratch sandbox with their observed output and toolchain cleanly separate from unexecuted fragments, pseudocode, or `[INTENTIONALLY INVALID / BUGGY]` debugging examples.

- **Retention & Revision Economy:** Embed lightweight memory aids where learners actually need recall—question-recognition cues ("spot this pattern -> pick this tool"), concise decision rules, "check your answer" sanity checks, and a compact scannable closing summary tailored for 3-minute revision without dumping untaught jargon or bloated flashcard walls.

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
- **Concise, scannable titles:** Prefer crisp 2–5 word titles over verbose compound headings while preserving technical specificity whenever shortening would create ambiguity. Split comma- or conjunction-joined topic lists into clean subheadings. Name worked examples descriptively (`### Worked Example — Computing an Area`, never bare repeated `### Example`).
- **Anchor-safe unique headings & complete synchronized TOC:** Never emit duplicate headings anywhere in the same note (including `####` sub-steps inside worked examples—use bold block labels `**Step 1 — ...**` or unique example-scoped titles such as `#### Example 2 — Initial Condition` instead of repeating `#### Step 4` across examples), name checkpoints uniquely (`### Concept Checkpoint 1 — ...`), and keep **every** `H2`/`H3` (including `### Problem N` or `### Concept Checkpoint N` if `H3` is used, or use `#### Problem N` under `## Practice`) registered cleanly in the Table of Contents. Never place raw LaTeX `$ ... $`, subscript `_`, or bare double-underscore identifiers (`__closure__`, `__init__`—which Markdown parses as bold `<strong>`!) inside any heading referenced by `[[#...]]`; write clean plain-text ASCII headings (e.g., `### 3.2 Inspecting Closure Cells`) so Obsidian wikilink anchors never break or corrupt visible text.
- **Consistent capitalization:** Use consistent **Title Case** across major `H1`–`H3` headings within a note (retaining exact capitalization of technical identifiers, proper names, and abbreviations such as `NumPy`, `ROC-AUC`, `API`, `k-NN`, or `TCP/IP`). Do not arbitrarily switch between sentence case and Title Case across sibling headings.
- **Consistent document-level numbering:** Choose **either** a **Numbered strategy** (`## 4. Learning Algorithm` $\to$ `### 4.1 Update Rule`, `### 4.2 Training Trace`) **or** an **Unnumbered strategy** across all substantive sections in a note—never mix numbered and unnumbered substantive headings arbitrarily. Auxiliary headings (`Learning Objectives`, `Concept Checkpoint`, `Worked Example — ...`, `References`) may remain unnumbered under this semantic exception. Always synchronize TOC entries and intra-note links (`[[#Heading]]`) immediately after renaming or renumbering any heading.

### Table of Contents Integrity
When included, keep the Table of Contents concise, nested proportionally for complex chapters, and synchronized to final saved headings (`- [[#3. Sigmoid Function|3. Sigmoid Function]]` or `- [[#3.1 Definition|Definition]]`). Validate that every TOC entry and intra-note `[label](#anchor)` / `[[#Heading]]` target resolves to an actual heading before final delivery.

## 2. Semantic Paragraph Construction & Prose Voice

### Paragraph Boundaries, Openings & Historical Structure
Every paragraph must perform one primary teaching move (**Context**, **Definition**, **Intuition**, **Mechanism**, **Mathematical Explanation**, **Example**, **Interpretation**, **Consequence**, **Limitation**, **Qualification**, or **Transition**). Separate distinct moves into separate paragraphs rather than compressing context, outcomes, learning objective, and formal definition into one wall of text.
- **Opening progression (hook first, avoid dense front-loaded walls):** Open every substantive note with an inviting, relatable motivating problem or concrete scenario (a real question the learner immediately cares about) and a crisp 1–2 sentence plain-language core idea **before** heavy definitions, long bulleted Learning Objective syllabi, or multi-step pipeline diagrams. Keep `## Learning Objectives` concise and jargon-free (4–5 plain-language milestones rather than spoiling advanced concepts before intuition exists). Only include an opening `mermaid` overview if every node uses ordinary words already understandable at first glance (using `flowchart TD` for `>= 4` stages). Reserve full symbolic notation, formal derivations, and detailed taxonomy breakdowns for body sections rather than front-loading an entire unit roadmap before the core mechanism is taught.
- **Editorial economy & balanced chapter pacing (no artificial line caps):** Scale note length naturally to topic complexity, required prerequisite bridges, worked examples, and visual walkthroughs without artificially restricting depth—and maintain uniform, unhurried teaching depth from start to finish rather than expanding early sections and compressing late sections into terse reference checklists. Quarantine optional specialized extensions concisely in collapsible `> [!note]-` blocks or brief Further Reading notes. Always verify lead-in counts match actual bullets (`"Three properties..."` = 3 bullets) and separate named sub-concepts cleanly rather than burying a new concept mid-paragraph at the end of another.
- **Flexible density heuristics:** Aim for approximately 30–95 words (2–4 sentences) per explanatory paragraph, splitting overly dense `> 95–100`-word prose blocks cleanly into focused paragraphs when clarity improves. Short definitions may use one sentence; complex derivations or coherent arguments may run slightly longer when splitting would break coherence, without ever fragmenting into sterile one-sentence bullets.

### Voice, Sentence Clarity & Banned Filler
Write in the calm, precise voice of an expert technical educator and textbook editor:
- **Split overloaded chains:** When one sentence stacks three or more independent claims (`which..., allowing..., which can subsequently...` or a definition + qualification + example + condition + consequence + comparison), separate them into clear cause-and-effect sentences; keep long sentences only when their structure is clear and technically necessary.
- **Preserve precise terminology:** Introduce the technical term, define it clearly, explain its intuition, and demonstrate its use—never replace exact concepts with vague beginner substitutes.
- **Ban filler, dramatic phrasing & repetitive transitions:** Omit generic hooks, dramatic exaggeration (*"fatal flaw"*, *"catastrophic failure"*, *"dangerously close"*, *"revolutionary breakthrough"*), scripted filler (*"It is important to note that..."*, *"Before we delve into..."*, *"Let us now understand..."*, *"As we can clearly see..."*, *"In the fascinating world of..."*, *"It is worth mentioning that..."*, *"Now that we have understood..."*, *"In simple words"*, *"Imagine that"*, *"Inspect Figure..."*, *"Inspecting the..."*, *"Look closely..."*, *"Pause here"*, or *"Recall that..."* / *"Recall from physics/calculus..."* shortcuts skipping untaught rules), and repetitive rhetorical openers (*"Notice how..."*, *"Notice an important..."*, *"Notice also..."*, *"Notice why..."*, *"Crucially..."*, *"Two remarkable facts..."*, or overused *"Why does this happen?"*). State claims directly while retaining genuinely motivating questions where they advance reasoning.

## 3. Canonical Markdown Spacing, Newlines & Source Hygiene

### Block-Level Separation & Newline Semantics
Distinguish source line breaks, soft line breaks (rendered as spaces), explicit two-space hard line breaks (`  `), paragraph boundaries (blank line), and renderer-controlled spacing. Always place a single blank line between:
- Headings and following paragraphs or subsections (and promote comparisons or formulas directly under an `H2` into an `H3` whenever sibling subsections already use `H3`)
- Consecutive paragraphs
- Standalone bold block labels (`**Model Parameters**`, `**Where**`) and following lists, equations, or tables (never place a list immediately on the next line after a bold label)
- Introductory prose and lists, display equations (`$$...$$`), tables, code fences, callouts, or figures
- Display equations, code fences, tables, callouts, and figures and the following explanation

### Lists, Callouts, Dividers & Source Hygiene
- **Compact simple lists:** Keep short, parallel list items compact without inflating vertical gaps between every bullet; separate multi-paragraph list items cleanly with matching list indentation.
- **Callout interior spacing:** Leave a blank line before and after every callout, and quote **every** interior blank line with `>` so blockquotes never terminate prematurely. Separate distinct ideas, steps, or equations inside substantial callouts (such as warnings or multi-step solutions) with quoted `>` blank lines rather than packing consecutive sentences onto adjacent lines; keep genuinely short solutions compact.
- **Divider restraint:** Use `---` horizontal rules strictly at major structural breaks (never after every paragraph, equation, or subsection).
- **No stacked blank lines & no whitespace-percentage targeting:** Never insert two or more consecutive blank lines outside fenced code blocks as a layout hack, and never optimize for an artificial blank-line percentage.
- **File & line hygiene:** Enforce valid UTF-8 encoding, no raw C0 control characters other than intentional code tabs and LF (show any deliberately taught control as an escaped literal), consistent LF line endings, zero unintended tab characters outside tab-sensitive code fences, zero accidental trailing whitespace (while preserving intentional two-space Markdown hard breaks in prose and syntax-sensitive code indentation), valid fence nesting (e.g., four-backtick outer fences around Markdown examples containing triple backticks), and a single final newline at EOF.
- **Contextual source line wrapping:** Target 100–120 characters for ordinary prose lines wrapped semantically at sentence or phrase boundaries when practical. Always distinguish prose from long URLs, mathematical expressions, Markdown table rows, image alternative text, code blocks, and bibliographic citations—never blindly wrap sensitive tokens.

## 4. Visual Hierarchy, Progressive Disclosure & Callout Design System

Establish immediate visual distinction between primary concepts, formal definitions, supporting explanations, governing formulas, worked examples, warnings, optional advanced proofs, and revision takeaways using **Three-Layer Progressive Disclosure** ([math_gates.md](math_gates.md)) in native Obsidian Markdown without Dataview, Templater, custom JS, or color-only cues:
- **Layer 1 (Visible main path):** Motivation, essential prerequisites, core definitions, mechanisms, verified visuals, governing equations, central worked examples, interpretations, assumptions, and limits—completely readable with all `-` folds collapsed.
- **Layer 2 (Collapsed `-` depth):** Optional extended derivations, formal proofs, optional prerequisite refreshers, alternate intuition, extra examples, and failure deep dives.
- **Layer 3 (Distributed active learning):** Distribute brief active-recall prompts and quick checks immediately after major turning points (boundaries, updates, mechanisms) rather than clustering every checkpoint only at the end of long sections, pairing visible questions with collapsed `-` hints and solutions.

### Callout Semantics, Size Limits & Anti-Nesting
Callouts are selective semantic emphasis blocks, **not** containers for ordinary prose or full multi-stage worked examples:

| Callout | Educational Purpose | Default State | Size & Usage Rule |
|---|---|---|---|
| `[!info]` | Concise key definition or attribution | Visible | Short focused block only |
| `[!important]` | Essential governing invariant or result | Visible | Concise takeaway |
| `[!warning]` | Critical misconception, assumption, or failure limit | Visible | Place locally; organize multi-part warnings clearly |
| `[!example]` | Short focused demonstration ($\le 20$ lines) | `+` or `-` | **Never** wrap whole multi-stage worked examples |
| `[!example]- Derivation: ...` | Optional step-by-step algebra | Collapsed | Keep milestones visible outside |
| `[!example]- Proof: ...` | Optional formal proof outside declared objectives | Collapsed | **Never** hide a declared learning-objective proof |
| `[!note]` / `[!note]-` | Supplementary explanation / prerequisite / extension | Visible or `-` | Concise supplementary note |
| `[!tip]-` | Useful practical technique or alternate intuition | Collapsed | Short focused guidance |
| `[!question]` | Active-recall checkpoint | Visible | Or flat `### Concept Checkpoint` |
| `[!hint]-` | Optional checkpoint guidance | Collapsed | Avoid 3-level deep nesting |
| `[!success]-` | Verified answer or worked solution | Collapsed | Only mark verified when checked |
| `[!failure]` / `[!failure]-` | Inline error block (visible) or deep failure analysis (`-`) | Visible / `-` | Focused diagnostic case |
| `[!abstract]-` | Optional revision material | Collapsed | Concise cues only |

- **Learning-objective proof visibility:** Before collapsing any proof or derivation, check whether following it is part of the declared **Learning Objectives**. Keep declared-objective proofs accessible—full visible `Theorem` → `Proof Strategy` → `Proof` → `Interpretation` for advanced audiences, or visible `Proof Strategy` + essential argument with collapsible algebraic detail for beginners.
- **Structured multi-part warnings:** Organize substantial `[!warning]` callouts cleanly into distinct internal blocks (e.g., Requirement → Mathematical Consequence → Practical Correction) separated by quoted `>` blank lines rather than one dense warning paragraph. Never use callouts as substitutes for normal section architecture.
- **Worked examples belong under headings:** Present substantial worked examples under ordinary headings (`### Worked Example — <Title>`) adapting structure to complexity without duplicating parameters ([math_gates.md](math_gates.md)) rather than inside giant colored callout boxes.
- **Avoid deep callout nesting:** Do not nest `[!question]` $\to$ `> > [!hint]-` $\to$ `> > > [!success]-` (three-level nesting crushes reading width and breaks math on narrow screens). Prefer flat checkpoints (`### Concept Checkpoint` followed by visible prompt prose, `> [!hint]- Hint`, and `> [!success]- Solution`) or at most single-level `> > [!success]-` where clearly readable.
- **Callout density, spacing & titles:** Never place two distinct callouts (e.g., a Proof callout immediately followed by a Warning callout) back-to-back without at least a brief intervening transition sentence; never stack consecutive colored callouts across every subsection; give every callout a specific purpose-driven, plain-ASCII/Unicode title without raw `$...$` LaTeX (e.g., `Derivation: Why Pure-y Cancellation Works`, never `$x$-Cancellation` which can render as literal `$x$` inside HTML `<summary>` headers, and never *"Important information"*, *"Deep dive"*, or *"Understand this formula step by step"*).
- **Descriptive reference links & URL-parenthesis safety:** Format external web citations and Reference items with concise descriptive link titles (`[OpenStax University Physics — Simple Harmonic Motion](https://...)`) rather than printing bare unbreakable `https://...` URLs in visible prose/lists, which overflow `390px` mobile screens. Whenever an external URL contains literal parentheses `(` or `)` (common on encyclopedias and LibreTexts), percent-encode them as `%28` and `%29` (or wrap the target in `<https://...>`) so CommonMark never terminates `[label](url)` early and spills raw URL text into prose.

## 5. Table Design, Lists, Semantic Typography & Adaptive Formatting

### Table Engineering & Alignment
Use tables strictly for concise comparisons, structured datasets, notation blocks, parameter summaries, numerical values, and compact structured references—never as containers for multi-sentence essays or multiline derivations:
- **Compactness, mobile-safe column limits & uniform subsection hierarchy:** Restrict 4–5 column tables strictly to **compact numbers, short symbols, or 1–3 word labels**. Whenever cells contain multi-word explanations, method descriptions, equations, or snake_case function names (such as Recognition Matrices, Model Comparisons, Complexity Tables, or Worked State Summaries), use **at most 3 concise columns** (`Pattern | Method | Setup`) keeping mixed math+code cells under **`~35` chars** and placing secondary caveats/traps in bullets below the table so `360–390px` mobile screens never clip columns (`clippedScrollBlocks == 0`) or expand `scrollWidth`! For 2-regime comparisons across 5–6 properties, **transpose** the table into `Metric | Baseline | Modified` rather than creating a wide multi-column row. Keep short headers and at most one concise formula per cell (`~35–42`-char static width heuristic; avoid placing breakable binary operators like `\mp` right before long roots in narrow cells). Always separate list lead-in sentences from the first `-` bullet with a single blank line, ensure stated counts match actual bullet counts, add a brief lead-in sentence before any table that follows a figure attribution line (`*Source: ...*`), and caption all substantive data/summary tables in strict `Table 1..N` order without skipping earlier tables. Paired iterative state-trace tables MUST preserve identical columns and header symbols across every step. Inside worked examples and major derivations, keep sibling subdivisions unique and at uniform depth (e.g., bold `**Setup**`, `**Step 1 — ...**` labels rather than repeating identical `#### Step N` headings across examples), and split `> 95–100`-word prose paragraphs into focused 2–3 sentence paragraphs.
- **Anti-checklist variation & non-spoiling revision:** Never repeat identical sublabel pairs (`**Cause:**` / `**Symptoms:**`) across sibling subsections—vary prose openings naturally and pair diagnostics with a single scannable summary table. Keep `Concept Checkpoint` prompts testing **genuine transfer or boundary intuition** (never repeating a question already answered verbatim right above), and ensure the closing **Mental Model** summary covers the core equations and decision rules taught in the chapter.
- **Structured datasets & notation tables:** Present multi-observation training/example datasets sharing a common structure as compact tables (reserve matrix notation for when matrix operations are the focus). In comprehensive trailing **Notation Reference** tables (`| Symbol | Meaning | Domain / Shape |` or `Units`), give **every** independently meaningful symbol introduced in the body its own separate row (never merging distinct symbols like `a, b` or `C_1, C_2` into one row), while keeping local `Where:` blocks concise and avoiding isolated parenthesized units `($\text{m/s}$)` that strand punctuation across narrow line wraps (write `in $\text{m/s}$` instead).
- **Column alignment:** Left-align text (`---` or `:---`), right-align numeric columns (`---:`), and center (`:---:`) only short categorical indicators when helpful—never center all columns indiscriminately.
- **Math inside tables:** Keep table math short and single-line (using `\lvert`, `\lVert`, `\mid`, `\det` per [math_gates.md](math_gates.md) so raw pipes never split cells). Move derivations, wide matrices, and multiline equations into standalone display blocks.
- **Validity, captions & narrow screens:** Verify valid header separators, uniform column counts, escaped literal `\|`, and no accidental stray pipe rows. Add descriptive italic or bold table captions for substantial reference/comparison/experimental tables (skip captions on trivial 2–3 row tables). Ensure wide tabular data scrolls cleanly rather than clipping or wrapping into unreadable 1-word columns.

### Typography, Capitalization & Accessibility
- **Bold & italics:** Bold only the first meaningful introduction of a key term, short semantic labels, critical distinctions, or essential warnings—never bold whole paragraphs or fill sentences with competing bold words. Use italics lightly for captions, publication titles, and restrained emphasis (never long italicized prose blocks).
- **Consistent semantic label punctuation:** Use one uniform convention throughout each note—`**Label:** ...` (with colon) for inline labels, and bare `**Standalone Label**` (no trailing period or colon, followed by a blank line) for block labels. Never mix `**Given.**`, `**Find:**`, and `**Interpretation.**`.
- **Inline code vs. math, strict non-code backtick ban & uniform progression arrows:** Reserve backticks strictly for genuine programming code identifiers, functions, classes, methods, CLI commands, file paths, API arguments, and literal programming values (`StandardScaler`, `predict_proba()`, `learning_rate`, `float64`). **Never** wrap ordinary numbers, percentages, plain table category words (`Train`, `Bus`), figure annotation labels, quoted Mermaid diagram labels (never write `` `"..."` ``!), or invalid numeric-literal pseudocode dot expressions (write ordinal/prose references instead of uncompilable dot expressions) in monospace `` `...` `` backticks (use `$...$` for mathematical numbers/variables, plain `"..."` quotes or italics for figure/diagram labels, and plain text for table categories). Format mathematical variables, symbols, and numbers in LaTeX (`$x_i$`, `$\eta$`, `($\approx$)`), **never** wrapping literal TeX commands like `` (`\approx`) `` or math expressions inside code backticks, and never mix backticked tokens with math arrows (use `$2 \to 4$` or plain `2 -> 4`, never `` `2` $\to$ `4` ``). State toolchain/runtime version verification **once cleanly** (in Scope/Prerequisites)—**never** stamp repetitive runtime badges across every code block or leak internal test-harness phrasing (`"standalone harness"`).
- **Terminology capitalization & punctuation:** Preserve official spellings (`NumPy`, `PyTorch`, `TensorFlow`, `scikit-learn`, `ROC-AUC`) and lowercase ordinary technical concepts in running prose (`gradient descent`, `cross-entropy`, `maximum likelihood estimation`). Avoid stuffing long secondary explanations inside parentheses (split into separate sentences), keep comparison prose concise rather than 100-word single-sentence chains, and avoid excessive em dashes, semicolons, or decorative emojis.
- **List continuity with display math:** Never break an open bulleted or numbered list by inserting column-0 `$$ ... $$` display blocks and resuming bullets afterward—convert such multi-block bullets into bold-lead paragraphs or cleanly indented list continuations.
- **Non-color accessibility:** Never communicate warnings, categories, or distinctions solely through color or decorative Unicode symbols; every warning and contrast must remain clear in light mode, dark mode, high-contrast themes, and grayscale.

### List Selection, Subsections & Continuity
- Use **ordered lists** strictly for sequential procedures or staged steps, **unordered lists** for parallel non-sequential items, and **prose** for continuous reasoning.
- **Promote substantive bullets & dense topics into `H3` subsections:** When list entries represent independent algorithms, variants, evaluation pillars (such as threshold metrics, ranking/discrimination, probability calibration, threshold selection, and leak-free preprocessing), or multi-part limitations carrying assumptions, failure mechanisms, mitigations, and trade-offs with multiple paragraphs or equations, promote each entry to a dedicated `H3` subsection (keeping concise out-of-scope variant overviews in compact lists or tables). Inside limitation `H3` subsections, separate cause, symptoms, detection/mitigation, and trade-offs into clean, varied blocks rather than one overloaded paragraph—without forcing identical mechanical labels on every limitation.
- **Preserve list continuity:** Indent continuation paragraphs, equations, figures, or code blocks consistently under their parent list item, or split into subsections—never interrupt a numbered list with unindented top-level blocks and resume numbering afterward.

### Adaptive Block-Selection Policy (Avoid Rigid Uniformity & Visual Exhaustion)
Select presentation structures from conceptual complexity, learner level, mathematical density, educational purpose, host capabilities, and nearby context—never converting formats mechanically or forcing uniform definition/intuition/takeaway templates onto every subsection:

| Content Characteristics | Preferred Structure |
|---|---|
| One coherent explanation | Paragraph |
| Several parallel properties | Bulleted list |
| Several sequential operations | Ordered list |
| Independently substantial concepts | `H3` subsections |
| Repeated structured records / datasets | Compact Markdown table |
| Important mathematical relationship | Standalone display equation |
| Multi-step mathematical reasoning | Vertically `aligned` derivation |
| Spatial, geometric, or function-curve relationship | Verified web raster image (`PNG`/`JPEG`/`WebP`) |
| Repeated algorithm states | Compact state-trace / epoch summary table |
| Conditional process, workflow, architecture, or derivation overview | Concise native Obsidian `mermaid` diagram |
| Brief important warning | Structured `[!warning]` callout |
| Optional advanced explanation | Collapsible `[!note]-` / `[!example]-` block |
| Essential conceptual reasoning | Visible prose (never fold-only) |
| Practice answer | Collapsible `[!success]-` solution |

**Anti-Conversion Guard:** Never mechanically convert every paragraph into bullets, every list into a table, every bullet into a subsection, every process into a flowchart, every definition into a callout, every example into an identical label template, or every explanation into a diagram. Resolve competing formats by what the learner must do next, and preserve ordinary coherent prose where prose communicates best.

## 6. Rendering Layers, Responsiveness, Theme Neutrality & Optional CSS

Treat formatting quality across **eight distinct validation layers**, and report honestly which layers were checked:
1. Source syntax inspection (`UTF-8`, LF, wrapping, hygiene)
2. Structural Markdown validation (YAML, headings, fences, tables, callouts, links)
3. Mathematical parser / static syntax & environment validation
4. Generic rendered preview
5. Target application rendering (Obsidian desktop / mobile)
6. Theme compatibility (light, dark, high-contrast, custom themes)
7. Responsive layout across representative content-container widths (`360 px` narrow mobile, `430 px` typical mobile, `640 px` split desktop pane, `900 px` comfortable desktop, `1200 px` wide desktop)
8. Human or model-assisted visual inspection

- **Alignment & reading width:** Keep prose and headings left-aligned (never fully justified or manually spaced with repeated spaces/tabs/invisible characters). Avoid excessively narrow nested containers or deep list indentation that crushes reading width.
- **Concrete rendering inspection targets & intentional scroll:** Inspect heading wrapping, paragraph readability, equation overflow, table overflow, figure clipping, figure sizing, Mermaid node wrapping, Mermaid diagram width, callout indentation, collapsible section behavior, list numbering, image alignment, caption placement, math rendering, and internal navigation. Allow intentional horizontal scrolling for genuinely wide matrices, datasets, complex tables, code lines, or long URLs—never clip text/columns, silently hide columns, or shrink text/diagrams until unreadable. Never substitute generic Markdown preview as Obsidian validation or claim mobile/theme compatibility without live inspection.
- **Optional CSS policy:** Generated notes must remain completely readable in plain Obsidian (light and dark) with **zero custom CSS**. If optional CSS is ever documented for a user's vault, keep it optional, narrowly scoped via a note `cssclasses` selector (never globally overriding unrelated notes), theme-variable-aware across light/dark modes, clearly documented, and never used as a substitute for valid Markdown structure.

## 7. Redundancy Economy, Evidence, Cohesion & Obsidian Integrity

- **Content economy, checkpoint-to-exercise novelty & subsection-contract delivery:** Audit and eliminate duplicated definitions, duplicated formula explanations, repeated worked-example inputs across title/statement/Given/setup, figure captions repeated verbatim in the intro or interpretation paragraph, mechanical per-section recaps, empty headings, and template placeholders—while preserving intentional retrieval repetition where it reinforces memory. End-of-chapter `Practice` / `Exercises` MUST use **fresh inputs, data structures, and scenarios** rather than duplicating inline `Concept Checkpoint` questions verbatim; and every function, algorithm, or verification helper promised by an `H3` heading or intro (`### 6.3 ... and Structural Verification`) MUST be implemented and demonstrated inside that exact subsection rather than silently deferred elsewhere.
- **Mathematics & visuals:** Follow [math_gates.md](math_gates.md) (`MATH-001`—dedicated `$$` delimiter lines, vertical `aligned` derivations with rendered/mobile width control, promoted primary definitions, full-precision numerical consistency with `\approx`, adaptive deduplicated worked examples, separated unseen inference where taught, no `==highlight==`, `\color{...}`, raw HTML spans, or equation code fences) and [representations.md](../docs/procedures/authoring/representations.md) (`VIS-001`—strict exclusive Web Raster `PNG`/`JPEG`/`WebP` + native Obsidian `mermaid` allowlist, zero standalone SVG or locally generated visuals, visual-first concept coverage, concise HTML-free Mermaid nodes (`2–6` words), 3-way non-redundant context/caption/interpretation separation, and compact attribution).
- **Obsidian integrity:** Validate YAML frontmatter ([properties-policy.md](../docs/properties/properties-policy.md)), wikilinks and heading anchors ([revision-and-linking.md](../docs/procedures/updating/revision-and-linking.md)—never emit dead wikilinks to nonexistent notes), balanced code fences, balanced LaTeX delimiters/braces, and exact local web raster paths.
- **Evidence:** Read supporting passages before citing; attach locators (`page`, `section`, `timestamp`) near claims; never cite bare root-domain homepages (`[UNVERIFIED]` when no deep link exists); separate observed source statements, inference, expected behavior, and observed execution. Independent non-strict notes include a concise **References** section citing primary authoritative sources.
- **Anti-template leakage & calm prose:** Keep internal planning, quality rubrics, and audit jargon invisible (*"fixture"*, *"canonical example"*, *"artifact"*, *"acceptance criteria"*, *"verification gate"*, *"epistemic boundary"*, *"mechanism reconstruction"*, *"conceptual inflection point"*, *"representation correspondence"*, *"operational phase"*, *"intellectual dependency"*, *"original audit"*, *"5-Part Inline Error"*, *"Micro-Skeleton"*, *"Layer 1/2/3"*, *"Pre-Finalize Sweep"*, *"Gate A..J"*, *"VERIFY-1..6"*) and ban robotic meta-headings or repetitive limitation sublabel copies (*"Computational Purpose"*, *"Taxonomic Lineage"*, *"Parameter Synthesis"*, *"Operational Mechanism Reconstruction"*, *"Epistemic Boundaries"*, *"Source-Preserving Educational Reconstruction"*, *"Comparative Realization Analysis"*, *"Unlabeled Transfer"*, *"4-Part Misconception"*, *"Assumption being made"* / *"Why the method depends on it"*).
- **Validation:** Review generated notes manually against [verification-checklist.md](../docs/procedures/review/verification-checklist.md) (`F01`–`F23` structural checks, `V01`–`V14` strict visual media checks, `E01`–`E28` editorial review heuristics with false-positive guardrails via [educational-editor.md](../docs/procedures/review/educational-editor.md), and the unified 100-point quality rubric in [theory-rubric.md](../docs/procedures/review/theory-rubric.md)), distinguishing static syntax inspection from live Obsidian UI rendering.
