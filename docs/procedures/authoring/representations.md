# Strict Visual Media Governance, Web Image Intelligence & Mermaid-First Diagrams (`VIS-001`)

Plan visuals proactively during `AUTHOR-4` concept planning rather than treating figures as late decorations. Every substantive concept that genuinely benefits from visual clarity must be paired beside its matching explanation with either a **verified web-sourced raster image** or a **concise native Obsidian `mermaid` diagram**—never clustered only in the introduction, dumped in a trailing gallery, or forced as decorative stock imagery.

## 1. Exclusive Visual Media Allowlist & Absolute Standalone SVG Ban (Non-Overrideable)

**Permitted Visual Media Inside Generated Notes (Exclusive Allowlist):**
1. **Verified web-sourced raster images (`PNG`, `JPEG`, `JPG`, `WebP`)** originating from legitimate web sources (plus supplied raster figures from user source material in `M2`/source-grounded notes). Other raster formats are allowed only if explicitly permitted by this policy and supported by the target renderer.
2. **Native Obsidian `mermaid` diagrams** authored as ` ```mermaid ... ``` ` source blocks in Markdown.

**Absolute Prohibition on Standalone SVG & Locally Generated Graphics:**
Generated notes and their delivered asset folders must **NEVER** produce, retrieve, convert, or embed:
- Standalone `.svg` or `.svgz` files, remote SVG URLs, inline `<svg>` markup, `data:image/svg+xml` data URIs, Base64-encoded SVG images, or SVG embedded via HTML, Markdown, or Obsidian wikilinks.
- **No circumvention:** Never rename `.svg` to `.png`, locally rasterize or convert a generated SVG into PNG, screenshot a prohibited local vector drawing, or retrieve a remote URL that serves SVG content despite a `.png`/`.jpg` filename. (Legitimate provider-served raster renditions of web graphics are allowed only when the downloaded response is genuinely raster, its license permits reuse, and original creator attribution is preserved.)
- **No locally generated plots or illustrations:** Never generate Python, Matplotlib, Seaborn, Plotly, D3, HTML-canvas, or locally constructed PNG charts/diagrams, AI-generated educational illustrations (`generate_image` or equivalent), or ASCII-art graphs. Python and computational tools may verify numbers, math, data, or image signatures, **never** generate embedded visual media.

**Mermaid Internal-Rendering Exception & Content Exceptions:**
- Mermaid diagrams remain explicitly permitted: Markdown note source contains `mermaid` code blocks, and internal SVG rendering by the Mermaid viewer is allowed. Exporting a Mermaid diagram as a standalone `.svg` attachment is **prohibited**.
- Ordinary prose discussing SVG, inert non-executed code examples teaching SVG syntax, and repository branding icons outside generated note deliverables remain permitted.

**Strict Precedence:** This allowlist overrides host capabilities, presets, previous diagram instructions, and visual-scoring incentives. A generated note containing a prohibited SVG or locally generated visual asset **fails acceptance regardless of its editorial score**.

## 2. Visual-First Concept Planning, Ambition Heuristics & Media Routing

### 15-Question Concept-Level Visual Opportunity Analysis
Analyze every substantial concept during `AUTHOR-4` planning (and record the plan in [adaptive-engine.md](adaptive-engine.md)):
1. What is being taught?
2. Does the concept involve geometry?
3. Does it involve a mathematical function?
4. Does it describe an algorithm?
5. Does it describe a transformation?
6. Does it compare competing techniques?
7. Does it describe a sequence or hierarchy?
8. Does it involve an architecture?
9. Does it require understanding spatial relationships?
10. Would a visual materially improve understanding?
11. Can Mermaid accurately represent the relationship?
12. Is a suitable web raster image required?
13. Would a table or equation be sufficient?
14. Where should the visual appear?
15. Does the visual duplicate another visual?

**Semantic Judgment Rule:** Never trigger diagrams mechanically from bare keywords (*"graph"*, *"vector"*, *"matrix"*, *"algorithm"*). Teaching boundary geometry or a multi-step loop warrants a visual; mentioning a term once or referring back to an earlier diagram does not.

### Learning-Objective Visual Contracts & Abstraction-Level Matching
Replace bare topic-level relevance (*"Find an image about logistic regression"*) with **exact learning-objective relevance** recorded in `visual_plan` ([adaptive-engine.md](adaptive-engine.md)) **before** searching. Every substantial visual opportunity must define: **(1)** exact `learning_objective`, **(2)** intended `audience` & conceptual difficulty, **(3)** required visual relationship & mathematical variables, **(4)** `required_elements` & readable labels, **(5)** desired detail level, **(6)** `avoid` list (concepts, notations, or premature comparisons that add cognitive clutter), **(7)** `preferred_visual` structure, **(8)** intended placement, and **(9)** how the learner should interpret the figure. Never treat a technically related figure as sufficient merely because it shares the chapter topic.

Match visual complexity strictly to the learner's current conceptual stage—introducing advanced multi-class or multi-model comparisons **only after** establishing their prerequisites:

| Concept Being Taught | Preferred Image | Avoid Initially |
|---|---|---|
| **Binary classification threshold** | Single sigmoid curve with labeled threshold & predicted class regions (for logistic/probability models only) | Multiclass (OvR/multinomial) boundaries; sigmoid curves on hard-step perceptrons |
| **Hard-step perceptron activation** | Step function jumping discontinuously at $z = 0$ (never smooth S-curve) | Smooth sigmoid/logistic curves or softmax curves |
| **Linear decision boundary, normal & bias** | 2D separating line/hyperplane showing normal vector $\mathbf{w}$, bias shift, and margin geometry | Unannotated black-box scatter plots without hyperplane orientation |
| **Training update & geometric margin** | Vector rotation showing $\mathbf{w}_{\text{new}} = \mathbf{w} + y_i\mathbf{x}_i$ rotating toward misclassified point | Unrelated gradient-descent valley contours |
| **XOR linear inseparability** | 2D parity quadrant plot proving no single line separates `(0,0),(1,1)` from `(0,1),(1,0)` | Text-only truth tables without 2D geometry |
| **Linear decision boundary** | Two classes in 2D with one straight separating line & class regions | Multi-classifier comparison grids |
| **Threshold adjustment** | Same fitted probability model with shifted contours/boundaries | Different fitted models without explanation |
| **Binary ROC curve** | Single binary ROC curve with TPR/FPR axes, diagonal & threshold points | Micro/macro-averaged multiclass ROC curves |
| **Binary cross-entropy loss** | Dual-curve plot ($y=0$ and $y=1$) sharing predicted-probability axis | Advanced multi-objective loss catalogs |
| **$L_1$ vs. $L_2$ regularization** | 2D diamond vs. circle constraint geometry with loss contours | High-dimensional research optimization plots |
| **Function sensitivity / derivative** | Function curve paired with its derivative graph | Unrelated activation-function catalogs |

### Visual Ambition Heuristics & Per-Section Coverage Review
Plan visual coverage proportionally to concept richness (these are planning heuristics, not mandatory quotas—proof-heavy math needs fewer images while architecture/ML chapters need more, and decorative filler is prohibited):

| Note Complexity | Candidate Visual Opportunities |
|---|---:|
| Short conceptual note | 1–3 |
| Medium theory note | 4–8 |
| Long technical note | 8–15 |
| Comprehensive visual-heavy chapter | 12–20+ |

Assign each candidate priority (`essential`, `high_value`, `optional`, `unnecessary`—never emit unnecessary visuals). **Before finalizing, inspect every major section** and record its coverage status (`web_image`, `mermaid`, `both_distinct`, `nearby_visual_sufficient`, `table_or_math_preferred`, `unnecessary`, or `unavailable_with_fallback`) so inherently visual chapters are never silently skipped.

### Mermaid-First vs. Web-Raster Media Routing

| Concept Type | Primary Permitted Media | Why |
|---|---|---|
| Algorithms, conditional loops, branching logic (e.g., stable numerical branches) | **Mermaid** (`flowchart TD`) | Clear process flow & stopping conditions |
| Model/system architectures, multiclass pipelines, leak-free preprocessing | **Mermaid** (`flowchart TD`/`LR`) | Clean component dataflow without pixel clutter |
| Derivation strategies, probability/score transforms, state transitions | **Mermaid** (`flowchart`/`stateDiagram-v2`) | Highlights structural sequence & dependency |
| Sequences, hierarchies, timelines, entity relationships | **Mermaid** (`sequenceDiagram`/`mindmap`/`timeline`/`erDiagram`) | Broadly supported structural views |
| Mathematical functions, sigmoid/activation/loss curves, Taylor approximations | **Verified Web Raster** (`PNG`/`JPEG`/`WebP`) | Requires accurate continuous/asymptotic geometry |
| Geometric constructions, 2D decision boundaries, $L_1$/$L_2$ constraint regions | **Verified Web Raster** (`PNG`/`JPEG`/`WebP`) | Mermaid cannot plot accurate coordinate geometry |
| Probability distributions, confusion matrices, ROC/PR curves, calibration plots | **Verified Web Raster** (`PNG`/`JPEG`/`WebP`) | Requires accurate graphical curves or grids |
| Physical schematics, circuits, scientific imagery, historical photographs | **Verified Web Raster** or supplied figure | Authentic domain/archival visual detail |
| Exact numeric progress or worked-example data when web image mismatches | **Markdown table / math** (or supported Mermaid chart if verified) | Preserves exact worked numbers honestly |

### Domain-to-Visual Function Matrix (Select Representation by Educational Role)
Match each visual to the specific **educational function** required by the domain—never inserting generic visuals when a domain-native diagram or structured table teaches better:

| Domain | Primary Visual Function | Preferred Permitted Representation(s) |
|---|---|---|
| **Mathematics** | Function/derivative geometry, phase portraits, integration regions; method-selection branching | Verified web raster plots (`PNG`/`JPEG`/`WebP`); `mermaid` decision/derivation trees |
| **Programming & CS** | Memory addresses, pointers, stack/heap lifetimes, struct padding; execution/control flow | Structured Markdown memory-layout tables or verified web raster memory diagrams; `mermaid` control/state flows |
| **ECE & Circuits** | Circuit schematics with terminal polarities, Bode/waveform/$I$–$V$ curves; signal flow & FSMs | Verified web raster schematics/waveforms (`PNG`/`JPEG`/`WebP`); `mermaid` signal-flow/state diagrams |
| **Physics** | Free-body vectors, field lines, symmetry Gaussian/Ampèrian surfaces, optics/apparatus | Verified web raster physics diagrams (`PNG`/`JPEG`/`WebP`); `mermaid` causal/experimental workflows |
| **AI / ML & Deep Learning** | Decision boundaries, loss/ROC/calibration curves, tensor/attention grids; training vs. inference flows | Verified web raster curves/architectures (`PNG`/`JPEG`/`WebP`); `mermaid` pipeline & branch diagrams |
| **Cybersecurity** | Asset/trust-boundary crossings, attack-vs.-defense request flows | `mermaid` trust-boundary & sequence diagrams; verified web raster architecture references |
| **Biology & Chemistry** | Cellular/anatomical structures, 3D molecules, orbitals, reaction coordinates; regulatory loops | Verified web raster structures/curves (`PNG`/`JPEG`/`WebP`); `mermaid` pathway/feedback diagrams |
| **Humanities & Social Sciences** | Historical maps, archival artifacts, economic supply/demand curves; chronologies & argument structure | Verified web raster maps/curves/artifacts (`PNG`/`JPEG`/`WebP`); `mermaid` timelines & causal maps |

## 3. Intelligent Web Raster Retrieval, Content Verification & Provenance

### Open-Web Discovery Rule (Never Restrict to Wikipedia / Wikimedia Commons)
Search across the **entire open web** for the **clearest, best-labeled, easiest-to-understand, and most mathematically accurate** educational raster image (`PNG`, `JPEG`, `JPG`, `WebP`)—including official technical documentation (`scikit-learn`, `PyTorch`, `TensorFlow`, `NumPy`, `MDN`), university course notes and slides, open/online textbooks (*Dive into Deep Learning*, *OpenStax*, *Stanford CS229/CS231n*), high-clarity engineering tutorials and guides (*Google ML Crash Course*, *Distill*, *Machine Learning Mastery*, *GeeksforGeeks*, *StatQuest*), research paper figures (*arXiv*, *NeurIPS*, *ACL*), educational GitHub repositories, scientific agencies, and Wikimedia Commons as just **one option among many**.
- **Explicit ban on Wikimedia-only bias:** Never restrict queries to `site:wikipedia.org` or `site:wikimedia.org`, and **never** settle for a sparse, poorly labeled, or harder-to-read Wikipedia diagram merely because it carries a Creative Commons badge when a noticeably clearer, better-labeled educational figure exists elsewhere on the open web.

### Concept-Specific Search, Change-State Preference & Complexity Budget
Never search using only the overall note title or broad topic labels (e.g., `"Logistic regression decision boundary"`, `"Classification threshold graph"`, `"ROC curve machine learning"`, `"Cross entropy graph"`). Formulate targeted queries naming the **exact educational relationship, required labels, and beginner/exclusion qualifiers** across multiple providers and domains (e.g., *"Binary logistic regression two classes one straight decision boundary labeled prediction regions"*, *"Sigmoid probability curve classification threshold 0.5 0.7 labeled predicted class regions"*, *"Simple binary ROC curve TPR FPR labeled classification threshold points beginner explanation"*, *"Binary cross entropy loss two curves actual labels y=0 and y=1 predicted probability axis"*).
- **Prefer visuals that demonstrate change:** When teaching how a parameter shifts outcomes (threshold adjustment, learning rate, regularization strength, sigmoid slope, bias shift, model complexity, feature scaling, or class balance), prioritize comparable before/after or multi-state visuals on the **same** fixed dataset/model—never present a static comparison or distinct dataset/model fit as a single-parameter experiment unless the source establishes that relationship.
- **Visual Complexity Budget (contextual introductory heuristic):** For beginner-friendly introductory figures, prefer one central relationship, distinguishable elements, minimal unrelated text, readable axis labels, a small purposeful legend, strong contrast, familiar notation, and direct region labels—avoiding multi-model catalogs, unnecessary 3D plots, dense research legends, embedded tables, excessive annotation, and unexplained abbreviations (relaxing this budget only when the target concept requires advanced complexity and prerequisites are established).

When a learning task requires coordinating positions, shaded regions, alignments, or overlapping time windows, plan a figure the learner can read to make the decision. Give names, units, and an observation to test. A sequential event table can preserve the working, but it cannot show a shared spatial or temporal reference at a glance. If the figure uses unfamiliar labels, choose an equivalent labeled figure when available or provide a short key for just the labels used in the task.

### Match the Representation to the Learner's Decision

For an essential or high-value visual, name the inference the learner must make directly from it. Check that the figure shows the information required to make that inference, including direction, boundary, geometry, or shared reference where relevant. A structural overview can teach order while a separate representation teaches geometry or timing. If two representations jointly carry the reasoning, identify the common states or labels and guide the learner across them.

On review, attempt the inference using the visible marks and nearby explanation. A fallback meets the objective only when it preserves the relevant relationship. Record any remaining gap with the missing relationship and affected objective. Put the limitation in the delivery summary if it changes what the note enables.

### Multi-Candidate Evaluation, Mandatory Inspection, Eligibility Gate & Pedagogical Rubric
For high-value visual opportunities, inspect **3–5 candidates** across different educational domains when retrieval capabilities permit (expanding queries if candidates are insufficient, and stopping once mandatory criteria and strong educational fit are achieved). **Inspect the actual image** whenever visual inspection is supported—search snippets, titles, and page descriptions never substitute. If the host cannot visually inspect candidate images, record `image_inspection: unavailable_unverified` honestly rather than claiming visual inspection occurred. Never select a weak or overly complex diagram merely because its source is prestigious.

1. **9-Point Mandatory Image Eligibility Gate (reject before scoring if any fails):**
   - Depicts an incorrect mathematical operation or model family for the concept being taught (**mandatory hard reject:** e.g., smooth sigmoid/logistic curves illustrating a hard-step Perceptron, wrong sign/operator labels, or mislabeled `"Decision Bound"`), OR represents the wrong abstraction stage, OR has unreadable required labels, OR shows severe small-sample noise/sawtooth oscillations contradicting smooth textbook explanations, OR uses a prohibited format (`.svg`, local plot, AI art), OR has fabricated source/provenance, OR lacks usable access / carries stock watermarks (`Shutterstock`, `Getty`, `AdobeStock`), paywalls, or stripped copyright marks, OR cannot be retrieved/delivered, OR contradicts surrounding prose. *Aesthetics never override an eligibility failure, and omitting a mathematically misleading image beats keeping a confusing one.*
2. **8-Criterion Pedagogical Image Quality Rubric (100% — evaluate eligible candidates without fabricating scores):**

| Criterion | Weight | What to Compare |
|---|---:|---|
| **Exact learning-objective alignment** | 25% | Matches the section's `learning_objective` and `required_elements` directly |
| **Intuition-building ability** | 25% | Makes the core mathematical or conceptual relationship immediately visible |
| **Beginner accessibility** | 15% | Matches learner stage without `avoid`-list premature concepts |
| **Visual simplicity** | 10% | Minimal cognitive clutter within the visual complexity budget |
| **Label clarity** | 10% | Crisp axes, legends, threshold points, and direct region annotations |
| **Notation compatibility** | 5% | Uses standard or cleanly mappable variable conventions |
| **Visual aesthetics** | 5% | Clean resolution, contrast, and light/dark legibility |
| **Integration with surrounding text** | 5% | Connects cleanly to pre-figure setup and post-figure interpretation |

3. **Explanatory-Burden Test & Selection Justification:** Before finalizing any eligible winner, ask: *"Does this image make the intended explanation easier, or does the learner need an additional explanation merely to understand unrelated details in the image?"* Deprioritize or reject unnecessary cognitive load (without penalizing meaningful domain interpretation), and briefly record in `candidates_compared` why the winner beat rejected alternatives.

### Source Attribution, Pragmatic Personal-Study Referencing & Actual Raster Signature Checks
- **Reuse for shared artifacts:** Verify the intended reuse on the asset's source or rights page, and record the license or permission and required credit. If reuse cannot be established, choose another eligible image or link to the source without embedding its asset.
- **Pragmatic attribution for personal Obsidian study notes:** Always verify the real source page URL and include clean source attribution (`*Source: [Source Page Title](<verified-source-url>)*`, adding creator/author and license **when stated on the source page**). Do **not** reject a superior, well-labeled open-web educational diagram for personal study notes merely because its webpage omits an explicit Creative Commons license tag—record `license: <stated license | not stated on source (personal study reference)>` transparently in the internal `asset_record` so the learner knows which figures carry explicit open licenses if ever published publicly.
- **Uncompromised ethics & verification:** Never strip watermarks or copyright notices, never bypass paywalls, never embed watermarked stock previews, never fabricate URLs or provenance, and never bypass the strict `PNG`/`JPEG`/`JPG`/`WebP` + `mermaid` allowlist.
- **Verify actual binary raster content:** Check non-empty download, MIME type, actual file signature (`PNG`/`JPEG`/`JPG`/`WebP`), pixel dimensions, readable labels, and source match. Reject SVG payloads disguised as `.png`/`.jpg`.
- **Avoid misleading custom-data claims:** Never claim a generic web image depicts the note's exact worked-example dataset unless verified. Label generic web plots accurately as conceptual/reference illustrations and keep exact worked-example numbers in math or tables.
- **Asset Provenance Record (stored in internal manifest, zero placeholders):**

```yaml
asset_id: <id>
media_type: web-raster
format: <png | jpeg | jpg | webp>
educational_purpose: <what learner observes>
source_page: <verified-source-page-url>
image_url: <verified-direct-image-url>
creator: <stated creator/organization | site name>
license: <stated license | not stated on source (personal study reference)>
local_path: assets/<filename>.<ext>
verification:
  actual_raster_content: passed
  mathematical_relevance: passed
  asset_exists: passed
  attribution: passed
```

### Five-Step Visual Fallback Order (When Web Image Fails or Web Access Is Unavailable)
1. Search for an alternative legitimate web raster image (`PNG`/`JPEG`/`JPG`/`WebP`).
2. Use a concise `mermaid` diagram if it can accurately explain the concept.
3. Use mathematical equations or a structured Markdown table.
4. Provide clear textual explanation.
5. Record the unmet visual opportunity honestly in `unresolved_gaps`.
**Never** fall back to SVG, locally generated plots/PNGs, AI image generation, or fabricated URLs.

## 4. Mermaid-First Visual Quality & Compatibility Standards

- **Separate process structure from math, quote labels & ban HTML / ASCII-TeX traps:** Keep node labels concise, readable, and HTML-free in clean Unicode/prose (**2–5 words** for branching `flowchart TD` decision trees so `390px` mobile diagrams never shrink below legible font sizes; up to `2–6` words elsewhere, zero `<br/>` or HTML tags, wrapping quoted multi-line labels cleanly with literal `\n` only when needed). **Always wrap Mermaid node labels in double quotes (`A["Label"]`, `D{"Factors as g(x)h(y)?"}`, `S(["Start"])`) whenever they contain `( )`, `[ ]`, `{ }`, `:`, `/`, `=`, `,`, or math punctuation** (or quote all node labels by default) so Mermaid's parser never mistakes inner parentheses for node-shape delimiters. Never embed paragraphs, multi-equation assignments, unescaped/raw pipes `|z|` (use `abs(z)`), ASCII Greek/math transliterations (`gamma`, `zeta`, `<=`) when clean Unicode (`γ`, `ζ`, `≤`) matches prose, or raw ASCII-TeX (`w^T`, `x_new`, `p_hat`) inside Mermaid nodes. Keep node vocabulary beginner-accessible (avoid untaught jargon like `"pop outer frame"`). Also **never cite non-code Mermaid node labels inside inline code `` `...` `` backticks** in prose—quote (`"Is ζ < 1?"`) or italicize ordinary diagram labels instead, reserving backticks strictly for actual code identifiers.
- **Orientation (`TD` default, strict `LR` cap):** Default to **`flowchart TD`** (top-down) for all sequential workflows, pipelines, training loops, derivation overviews, and **any diagram with `>= 4` nodes** so labels stay crisp on desktop and narrow `390px` mobile views. Reserve **`flowchart LR`** strictly for ultra-compact `2–3` node diagrams.
- **Complexity, semantic shapes & valid branching:** Divide oversized all-in-one diagrams into coherent subdiagrams without fragmenting one workflow. Use semantic shapes: `([Start / End])` rounded pills, `[Process]` rectangles, `{Decision?}` diamonds, and `subgraph` grouping where helpful. Every `{Decision?}` diamond MUST have **at least two labeled outgoing branches** (`Yes` / `No`)—never emit a single-exit decision diamond, and never connect two parallel `if/else` compute branches into a merge node that recomputes a fresh formula while ignoring the branch outputs.
- **Theme-safe styling & broadly supported types:** Keep styling minimal and readable in both light and dark Obsidian themes (no bright hardcoded fills, gradients, or excessive CSS classes). Prefer `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`, `erDiagram`, `mindmap`, or `timeline`.
- **Structural intuition, internal-node bridge wiring, valid step logic & phase separation:** Every Mermaid diagram must add structural intuition beyond merely repeating nearby prose. Verify: (a) **declare EVERY node inside its `subgraph ... end` block BEFORE writing any edge targeting or leaving it** (in Mermaid's parser, first mention assigns a node's scope—writing an edge targeting an undeclared node before `subgraph` pops the node into the root graph and breaks layout!), keep external splits/bridges cleanly outside subgraphs while wiring specifically to internal node IDs (NEVER targeting a `subgraph` container ID), and ensure non-terminal action boxes connect back cleanly (including explicit loop-back arrows whenever a node represents a repeating loop!) so `0` dangling dead ends or omitted return edges exist; (b) **zero dead-end producer nodes**; (c) **strictly valid chronological workflow wording** when depicting multi-stage pipelines or evaluations (separate train, validation/CV, and held-out test flows cleanly); (d) **strictly separated distinct operational phases** inside separate `subgraph ... end` blocks on **every** multi-phase or multi-level wrapper/factory diagram (for example, Training vs. Inference, Definition Time vs. Call Time, Compile-time vs. Runtime, or Setup vs. Measurement) wired AFTER both `end` blocks so phases never collapse into one misleading chain; and (e) **mandatory figure-directed lead-in, observation prompt, concise caption, and post-diagram walkthrough after EVERY Mermaid diagram citing ONLY literal visible rendered node labels—NEVER hidden internal Mermaid node IDs (`D`, `F`, `H`) that learners cannot see on screen** (never end a section immediately after a diagram caption, and never jump straight into a summary table without first explaining the diagram).
- **11-Point Mermaid Verification & Algorithm-to-Mermaid Semantic Parity:** Verify (1) balanced ` ```mermaid ` fence, (2) supported diagram type, (3) zero raw `|z|` or raw ASCII-TeX (`w^T`, `_hat`, `_new`), (4) zero `<br/>` or HTML tags inside node labels AND double quotes around any label containing `( )`, `[ ]`, `{ }`, `:`, `/`, `=`, or punctuation, (5) edges connect to internal node IDs (never `subgraph` container IDs) & pre-splits/bridges stay outside subgraphs + explicit loop-back arrows on iterative/loop nodes, (6) `>= 2` labeled exits on every `{Decision?}` diamond, (7) `TD` orientation for `>= 4`-node diagrams, (8) theme-safe styling, (9) **Algorithm-to-Mermaid Semantic Parity**—every loop counter, exact branch predicate, exact state update, and exact termination criterion matches the mathematical specification and verified code verbatim (with distinct phases cleanly separated), (10) figure-directed lead-in + observation prompt + caption + complete post-diagram walkthrough citing literal visible node labels (zero hidden node IDs) on ALL Mermaids, and (11) consistent notation matching body prose.

## 5. Figure Placement, 3-Way Non-Redundant Captions, Visual Reading Guidance & Attribution

Follow this adjacent teaching flow separated by single blank lines on **every** web figure and **every** Mermaid diagram:
1. **Pre-figure context & visual orientation (required on every figure):** Write a clear figure-directed 1-sentence setup telling the reader what axes, reference lines, or curves to watch for in the upcoming figure—never dropping any graphic unannounced after a generic sentence or equation. Also pair any geometric baseline failure or nonlinear separation explanation with a verified open-web figure whenever available.
2. **Visual & concise identifying caption:** Embed the locally saved verified web raster (`![Descriptive alt text](assets/<name>.png)` or `![[assets/<name>.png|600]]` with adjacent description) or `mermaid` block, followed by a concise **1-sentence identifying caption** (`*Figure 1. Logistic sigmoid function.*`).
3. **Post-figure landmark walkthrough, visual-series fidelity & observation prompt:** Directly inspect *every* line orientation (`horizontal` vs `vertical`), line style (`solid` vs `dashed` vs `dotted`), curve color, legend label, visible outlier point, and subplot shown in the saved image via `read_file` before drafting prose:
   - Never misstate literal visual properties (`"vertical 0.5 line"` when a reference line is **horizontal**, `"dashed"` when a line is **solid**, or `"below"` when a point sits **above** a boundary), ignore a visible outlier, misidentify plotted series, or skip a prominent series or subplot. Also never cite hidden internal Mermaid node IDs in walkthroughs or observation checks—always quote exact visible rendered node labels.
   - Explicitly explain **labels, visual relationships, concrete observations, and mathematical significance** directly after every figure (axes/legend mappings, geometric normals/margins, corner points on curves, symbol reconciliation, provenance, and what the figure does not establish).
   - **Active observation check:** Pair substantive explanatory figures with a concise observation-based prompt or verification cue (either inline in the walkthrough or immediately following) asking the learner to read a boundary, sign, inflection, failure region, or circuit/memory state directly from the diagram rather than scanning it passively. Omit redundant images whose idea is already completely clear from surrounding equations or code.
4. **Compact attribution (for web/adapted figures):** `*Source: [Source Page Title](<verified-source-url>)*` (appending `, Creator Name` and `, License Name` whenever stated on the source page, without cluttering prose with long raw URLs).

**Responsive Sizing:** Size images cleanly from resolution and complexity (`Compact` `350`–`450`, `Medium` `550`–`650`, `Large` `700`–`800`, `Full` `850`+ constrained to pane width) without distorted aspect ratios, unreadable tiny labels, or claiming centering/responsiveness without live inspection.

## 6. Fourteen Mandatory Visual Media Checks (`V01`–`V14`)

Verify every note in `AUTHOR-7` (`VERIFY-5`)—hard rejection on any SVG or locally generated visual asset:

| ID | Requirement | ID | Requirement |
|---|---|---|---|
| `V01` | No standalone `.svg`/`.svgz` assets in note or package | `V08` | All referenced local image paths resolve cleanly |
| `V02` | No raw inline `<svg>` markup (inert lesson code exempted) | `V09` | Verified source page attribution present (plus creator & license when stated on source; zero stripped watermarks) |
| `V03` | No `data:image/svg+xml` or Base64 SVG data URIs | `V10` | Balanced ` ```mermaid ` fences |
| `V04` | No remote SVG image embeds | `V11` | Supported, valid Mermaid syntax & semantic accuracy |
| `V05` | Actual binary raster signature matches `PNG`/`JPEG`/`JPG`/`WebP` | `V12` | No prohibited diagram formats (AI art, ASCII, HTML canvas) |
| `V06` | Images come from verified open-web educational sources or supplied raster material (selected for clarity & labeling across the full web, never restricted to Wikipedia/Wikimedia) | `V13` | No unresolved image placeholders or misleading data claims |
| `V07` | No locally generated plots/PNGs or SVG-to-PNG conversions | `V14` | Visual media allowlist enforced over host capabilities/presets |
