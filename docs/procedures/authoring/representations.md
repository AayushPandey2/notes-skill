# Visuals and Media (Web-Sourced Images Only — `VIS-001`)

Before drafting—beginning during section-level curriculum discovery and concept organization—inspect every major section to decide where an existing visual will materially remove guesswork. Place retrieved visuals at exact teaching transitions alongside the relevant explanation—never waited on until the end of drafting as a single token image, never clustered only in the introduction, never dumped in a trailing gallery, and never forced as decorative stock imagery.

**Absolute Prohibition on Image Generation (Non-Negotiable):** The agent must **NEVER create, draw, or generate images under any circumstances** while authoring notes. Strictly prohibit AI-generated images/illustrations, native image-generation tools (`generate_image` or equivalent), programmatic graphs/plots (Python, Matplotlib, Plotly, or any rendering library), custom SVG diagrams, Mermaid diagrams, ASCII diagrams, HTML/CSS/JS visual generation, and redrawing/recreating existing illustrations. **All newly acquired educational images must come from existing web sources or supplied user material.**

## 1. Purpose-Driven Visual Gate, Selection & 4-Level Source Hierarchy

Before introducing any visual, verify six questions: **(1)** What exact concept does it explain? **(2)** Why is a visual clearer than prose alone? **(3)** What relationship should the learner observe? **(4)** What labels, axes, and units are necessary? **(5)** How does it connect to surrounding prose? **(6)** Is the figure mathematically or technically accurate? Never add decorative images merely to satisfy a quota.

Select visuals by educational function rather than a fixed image count. On visually rich comprehensive chapters, retrieve and **distribute multiple distinct web-sourced images across different relevant sections**. Treat a visually rich comprehensive note containing only one token image (when `external_visuals` and acquisition are available) as a likely educational failure requiring review.

When visuals are warranted and `external_visuals` permission is granted ([source-fidelity.md](../sourcing/source-fidelity.md)), pursue existing web retrieval across reputable sources (**Wikimedia Commons, university educational resources, OpenStax and open textbooks, official technical documentation, established educational sites, research publications with reuse permissions, reputable scientific organizations**—preferring openly licensed and public-domain works) in this strict **4-level source hierarchy**:

1. **Supplied source figure:** Existing diagram/plot from the user's supplied material (`M2` / source-grounded notes, preserved where permitted).
2. **Verified existing educational web raster figure:** High-clarity `.png`, `.jpg`, `.jpeg`, `.webp` (or verified existing `.svg` only when downloaded from a reputable open source and supported by the target renderer—never self-generated) retrieved via permitted web/download tools, with checked source, reuse rights, and attribution, and visually inspected before embedding. Never confuse an image-search snippet, webpage URL, or thumbnail with a verified downloadable image.
3. **Clear prose, mathematics, native Markdown tables, or numerical/state traces:** Used **strictly when web image retrieval fails after query refinement or web access is unavailable/prohibited**, paired with an honest disclosure of the visual limitation (**never fall back to image generation**).
4. **Attributed reference link:** When local vault download is unavailable or restricted.

| Concept / Visual Function | Suitable Existing Visual Type |
|---|---|
| Mathematical function | Function plot / parameter-sensitivity curve |
| Algorithm or process workflow | Flowchart |
| Network or system architecture | Architecture diagram |
| Mathematical optimization | Loss surface or contour plot |
| Numerical comparison | Data chart |
| Classification boundary | Scatter plot / decision boundary diagram |
| Matrix / tensor operation | Structured matrix diagram |
| Probability / statistical distribution | Distribution plot or statistical visualization |
| Hierarchical relationships | Tree diagram |
| Process over time / protocol | Sequence diagram / state trace |
| Data or geometric transformation | Before-and-after diagram |
| Physical / electrical / biological system | Labeled schematic or apparatus/pathway diagram |
| Simple definitions / verbal distinctions | No image needed unless an existing visual resolves a misleading contrast |

**Provenance Labeling Rule:** Explicitly distinguish in caption or surrounding text whether an embedded visual is a **conceptual illustration**, **mathematical plot**, **simulated result**, **empirical experiment**, or **externally sourced image**—never present imagined or illustrative values as measured experimental results.

**Visual Applicability vs. Availability & Forbidden Formats (`VIS-001`):** Determine applicability at `AUTHOR-4` planning from **educational need** (never require the user prompt to say `"image"`, never infer `external_visuals` permission without checking [source-fidelity.md](../sourcing/source-fidelity.md), and never impose arbitrary counts). Distinguish five states cleanly: *(A) educationally unnecessary*, *(B) useful but externally prohibited*, *(C) useful, permitted, and host-capable* (search, download, inspect, embed, attribute), *(D) useful and permitted, but acquisition failed or host lacks capability* (log attempted queries or missing capability, fall back to prose/tables/traces, disclose honestly; bounded to `accepted_with_disclosed_limitations`), and *(E) fabricated or misleading* (Critical defect).

## 2. Multi-Representation Selection & Domain Overlays

Develop consequential concepts through complementary representations (**Verbal, Visual, Geometrical, Mathematical, Numerical, Physical, Computational**)—choosing modalities matched to the intellectual task, ensuring every representation describes the same underlying relationship, and explaining the connection between them explicitly:

- **Domain Visual Overlays:** *Electrical:* circuit topology + passive sign + response · *OS/Networking:* address/TLB/page-table maps, packet timelines · *Biology/Chemistry:* 3D structure/binding, pathway, energy profile · *Math/Algorithms:* transforms, function+derivative, pointer/window states · *ML:* failure contrast, foundation curves, sigmoid+derivative, ROC/calibration, $L_1$/$L_2$ geometry, bias–variance.

## 3. Section-Level Web Retrieval, Quality & Asset Integrity

Pursue existing web figures actively via this 7-step workflow: **(1)** identify the concept requiring visualization, **(2)** search reputable educational web sources, **(3)** inspect candidate images directly, **(4)** select the clearest accurate candidate, **(5)** verify source relevance, licensing, and reuse permissions, **(6)** download into the configured vault attachment folder when authorized, and **(7)** place beside the corresponding explanation.

### Visual Quality & Accessibility Inspection
Before accepting any retrieved or supplied image, verify visually:
- **Clarity & completeness:** Legible labels, sufficient contrast, clear structure, minimal ornamentation, accurate math symbols, meaningful axis labels, units, and legends where applicable—rejecting overcrowded plots, tiny unreadable text, misleading axis ranges, distorted proportions, unexplained abbreviations, or overlapping labels.
- **Accessibility & theme compatibility:** Provide meaningful descriptive alt text where Markdown `![descriptive alt](path)` syntax is used (never bare `![image](...)`), ensure figures remain legible in both light and dark themes, and never rely solely on red-vs.-green color differences (ensure labels, line styles, or markers distinguish categories).

### Web Image Acquisition Lifecycle & Strict Asset Integrity
Track `Needed -> Candidate found -> Source/rights checked -> Downloaded to vault attachments (via staging where permitted) -> Local image inspected -> Embedded -> Published with accepted notes -> Saved embed checked`:
1. **Check source & rights:** Verify identifiable educational/scientific/institutional/openly licensed sources and reuse rights within active `source_policy`. Preserve original source, creator (when available), license, and modification status. Never falsely attribute generated figures or claim uninspected sources were verified. Do not store downloaded educational images inside the Scriptorium skill repository.
2. **Download & inspect before publication:** Save `.png`, `.jpg`, `.jpeg`, or `.webp` with descriptive filenames using native tools (never custom downloader scripts) into `<Configured Target>/<Topic>/assets/` (or `assets/scriptorium/<video-id>/` for standalone `/scribe-ytnotes`) once accepted, avoiding unused files or empty directories and never deleting preexisting user assets.
3. **Asset integrity verification:** Verify exact local file existence, exact relative path, exact case-sensitive filename, valid extension, valid image dimensions, and readable contents before final delivery. Never reference a placeholder or unacquired asset.

### Image Retrieval Failure Protocol
If initial search fails: **(1)** refine search terms, **(2)** search alternative terminology, **(3)** check additional reputable educational sources, and **(4)** look for an equivalent existing illustration. If no suitable existing image can be retrieved (or web access is unavailable/prohibited), explain via clear prose, mathematics, Markdown tables, or numerical traces and **disclose the limitation honestly**—**never fall back to image generation**.

## 4. Visual Sizing, Placement, Captions & Teaching Flow

### Complexity-Based Image Sizing & Alignment
Choose display width from intrinsic resolution and diagram complexity rather than assigning one arbitrary width or upscaling low-resolution images into visible blur:

| Complexity Tier | Typical Use | Preferred Obsidian Width |
|---|---|---|
| **Compact** | Simple conceptual illustrations or small icons/components | `350`–`450` |
| **Medium** | Ordinary function plots, flowcharts, and single-panel diagrams | `550`–`650` |
| **Large** | Multi-branch architectures, detailed schematics, or dense plots | `700`–`800` |
| **Full readable width** | Multi-panel comparisons or wide timelines | `850`+ (constrained to pane width) |

*(Note: Setting `![[assets/<name>.png|600]]` controls display width in Obsidian, not centering; avoid raw HTML centering hacks unless supported styling is explicitly configured, and ensure images never overflow narrow/mobile panes.)*

### Teaching Around Images & Eliminating Caption Redundancy
Follow this uninterrupted local flow with single blank lines separating embed, caption, attribution, and interpretation:
1. **Before the figure:** Establish the problem, relevant concept, what the figure represents, and what the reader should observe.
2. **The figure & concise caption:** Embed the inspected asset (`![[assets/<name>.png|600]]` or `![Descriptive alt text](assets/<name>.png)`), followed by a **concise 1-sentence caption** identifying what the visual shows (`*Figure 3. Geometric comparison of L1 and L2 regularization constraints.*`) and separate ordinary-Markdown attribution (`Source: Exact Source Page Title — [Title](<verified-url>). License/attribution: <verified info>.`). **Never duplicate the full educational explanation inside the caption** and then repeat it immediately in the next paragraph.
3. **After the figure:** Decode axes, nodes, branches, or curves directly into the underlying variables, equations, or causal mechanism; trace concrete values/thresholds; state provenance (**conceptual illustration, mathematical plot, simulated result, empirical experiment, or externally sourced**) and what the figure **does not prove**; and add a flat `### Concept Checkpoint` (`> [!hint]-` / `> [!success]-`) when visual interpretation needs active reasoning.

## 5. Strict Visual Acceptance Gate (Before Publication)

Before accepting comprehensive notes, verify: **(1)** applicable visual learning objectives are covered by distinct web-sourced or supplied visuals where permitted and supported (not 1 token image on a visually rich chapter, and never `0` assets by substituting prose/tables when `external_visuals` and host acquisition are available), **(2)** all newly acquired images originate strictly from verified existing web sources with zero image-generation tools, rendering scripts, custom SVG, Mermaid, ASCII, or redrawn figures, **(3)** images are distributed meaningfully beside relevant prose with **Before / Image / Concise Caption / Attribution / After** context, **(4)** retrieval opportunities were not skipped without running the failure protocol, **(5)** every embedded image file exists at its exact case-sensitive vault path, opens readably with valid dimensions, legible labels, accessible non-color-only distinctions, and verified attribution/license, **(6)** captions do not duplicate adjacent interpretation paragraphs, and **(7)** retrieval failures (with attempted queries) or missing host capabilities are disclosed honestly in `unresolved_gaps` (bounding publication to `accepted_with_disclosed_limitations`).
