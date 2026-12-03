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

## 3. Intelligent Web Raster Retrieval, Content Verification & Provenance

### Concept-Specific Search & 14-Criterion Candidate Selection
Never search using only the overall note title (e.g., `"Logistic regression images"`). Formulate targeted queries naming the **mathematical relationship, diagram type, required labels, visual comparison, and variable conventions** (e.g., *"Logistic sigmoid function graph labeled probability and logit"*, *"Binary cross entropy loss graph for actual labels zero and one"*, *"L1 L2 regularization diamond circle constraint geometry"*).

Inspect multiple candidates when practical—never auto-selecting the first search hit—and evaluate all **14 criteria**: (1) conceptual relevance, (2) mathematical correctness, (3) visual clarity, (4) readable labels, (5) resolution, (6) notation compatibility, (7) source credibility, (8) license/redistribution permission, (9) absence of watermarks, (10) light/dark theme compatibility, (11) aspect ratio, (12) actual raster format, (13) availability, and (14) integration suitability.

### Source Credibility, License Verification & Actual Raster Signature Checks
Prefer university lecture materials with reuse permission, OpenStax/OER, official documentation, public-domain collections, Wikimedia Commons, government/scientific agencies, and openly licensed technical tutorials. **Source credibility and redistribution licensing are independent requirements:**
- Verify license/permission before downloading and packaging locally; preserve creator, source page, license name, license URL, required attribution, and modification status. Never strip watermarks or package unpermitted copyrighted images (use a permitted external reference link if redistribution is disallowed).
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
creator: <verified-creator>
license: <verified-license-name-and-url>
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

- **Separate process structure from math:** Keep node labels concise, descriptive, and action-oriented (**2–7 words heuristic**)—never embed full paragraphs, multi-equation assignments, or heavy formulas inside Mermaid nodes. Place equations and mathematical explanation immediately below the diagram.
- **Orientation:** Default to **`flowchart TD`** (top-down) for sequential workflows, mobile readability, long algorithms, training loops, and derivation overviews. Reserve **`flowchart LR`** (left-to-right) strictly for short 3–5 node pipelines or compact architectures that will not overflow narrow panes.
- **Complexity & semantic shapes:** Divide oversized all-in-one diagrams into coherent subdiagrams without fragmenting one clear workflow across needless mini-diagrams. Use semantic shapes: `([Start / End])` rounded pills, `[Process]` rectangles, `{Decision?}` diamonds, and `subgraph` grouping where helpful.
- **Theme-safe styling:** Keep styling minimal and readable in both light and dark Obsidian themes—avoid bright hardcoded fills, decorative gradients, excessive custom color classes, heavy borders, or excessive icons.
- **Broadly supported diagram types:** Choose from `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`, `erDiagram`, `mindmap`, `timeline`, or supported chart types—preferring broadly supported Obsidian Mermaid syntax when renderer version is uncertain.
- **11-Point Mermaid Verification:** Verify (1) balanced ` ```mermaid ` fence, (2) supported diagram type, (3) valid Mermaid syntax, (4) accurate nodes/edges, (5) accurate algorithm logic & stopping conditions, (6) appropriate `TD`/`LR` orientation, (7) concise readable node labels, (8) no unsupported styling assumptions, (9) adjacent placement, (10) notation match with prose, and (11) zero redundant duplication.

## 5. Figure Placement, 3-Way Non-Redundant Captions, Attribution & Responsive Sizing

Follow this adjacent teaching flow separated by single blank lines:
1. **Pre-figure context:** Establish what concept is taught and why the visual helps—without reciting the caption verbatim.
2. **Visual & concise identifying caption:** Embed the locally saved verified web raster (`![Descriptive alt text](assets/<name>.png)` or `![[assets/<name>.png|600]]` with adjacent description) or `mermaid` block, followed by a concise **1-sentence identifying caption** (`*Figure 1. Logistic sigmoid function.*`).
3. **Post-figure interpretation:** Explain the key insight (slopes, asymptotes, decision boundaries, branches), state provenance (**conceptual illustration, mathematical plot, simulated result, empirical experiment, or externally sourced**), and clarify what the visual does not prove—without repeating the caption.
4. **Compact attribution (for web/adapted figures):** `*Source: [Original figure](<verified-source-url>), Creator Name, License Name.*` (preserving any license-required credit without cluttering prose with long raw URLs).

**Responsive Sizing:** Size images cleanly from resolution and complexity (`Compact` `350`–`450`, `Medium` `550`–`650`, `Large` `700`–`800`, `Full` `850`+ constrained to pane width) without distorted aspect ratios, unreadable tiny labels, or claiming centering/responsiveness without live inspection.

## 6. Fourteen Mandatory Visual Media Checks (`V01`–`V14`)

Verify every note in `AUTHOR-7` (`VERIFY-5`)—hard rejection on any SVG or locally generated visual asset:

| ID | Requirement | ID | Requirement |
|---|---|---|---|
| `V01` | No standalone `.svg`/`.svgz` assets in note or package | `V08` | All referenced local image paths resolve cleanly |
| `V02` | No raw inline `<svg>` markup (inert lesson code exempted) | `V09` | Required source, creator & license attribution present |
| `V03` | No `data:image/svg+xml` or Base64 SVG data URIs | `V10` | Balanced ` ```mermaid ` fences |
| `V04` | No remote SVG image embeds | `V11` | Supported, valid Mermaid syntax & semantic accuracy |
| `V05` | Actual binary raster signature matches `PNG`/`JPEG`/`JPG`/`WebP` | `V12` | No prohibited diagram formats (AI art, ASCII, HTML canvas) |
| `V06` | Images originate from verified legitimate web/supplied sources | `V13` | No unresolved image placeholders or misleading data claims |
| `V07` | No locally generated plots/PNGs or SVG-to-PNG conversions | `V14` | Visual media allowlist enforced over host capabilities/presets |
