# Visual Intelligence, Zero-Execution Diagrams & Media (`VIS-001`)

Before drafting—beginning during curriculum discovery and `AUTHOR-4` planning—inspect every substantive concept to determine whether a visual will materially improve understanding. Place diagrams and figures at exact teaching transitions alongside the explanation—never waited on until the end of drafting as a single token image, never clustered in the introduction, never dumped in a trailing gallery, and never forced as decorative stock imagery or a fixed image quota.

**Zero-Execution Visual Boundary (Non-Negotiable):**
- **Permitted (Zero-Execution):** (1) Supplied source figures (`M2` / source-grounded notes), (2) **deterministic, mathematically verified static `.svg` diagrams** authored directly as clean vector files in `<Configured Target>/<Topic>/assets/`, (3) **native Obsidian `mermaid` code blocks** (when the target renderer supports Mermaid), and (4) **verified existing educational web images** retrieved within active `source_permissions` (especially historical photographs, real-world apparatus/microscopy, and authoritative published schematics).
- **Prohibited:** Executing plotting or rendering scripts (Python, Matplotlib, Plotly, R, shell downloaders), invoking AI/native image-generation tools (`generate_image` or equivalent), ASCII-art diagrams, HTML/CSS/JS visual widgets, unverified/fabricated assets, and decorative stock imagery.

## 1. Concept-Level Visual Opportunity Analysis

Perform visual planning at the **concept level**, not merely as a document-level image count. For each substantial concept, answer ten diagnostic questions:
1. What exact concept is being taught?
2. Is the concept spatial, mathematical, structural, procedural, comparative, or temporal?
3. Would a visual materially improve understanding beyond prose and equations?
4. What must the learner observe in the figure?
5. What visual type communicates that relationship most clearly?
6. Does the visual depend on exact mathematical formulas or worked-example data?
7. Can the current host render or create it accurately within `source_permissions`?
8. What technical and mathematical validation is required?
9. Where should the visual appear relative to prose and equations?
10. Is an existing visual or compact table already sufficient?

**Semantic Judgment Rule (No Keyword-Only Detection):** Never trigger a diagram mechanically because a word such as *"graph"*, *"vector"*, *"matrix"*, or *"algorithm"* appears. Judge from teaching depth and context: mentioning a boundary once needs no diagram, whereas teaching boundary geometry does; referring back to an earlier architecture needs no duplicate diagram; simple arithmetic needs no flowchart, whereas a conditional multi-branch or iterative loop does.

### Conceptual Structure to Visual Mapping

| Detected Conceptual Structure | Preferred Visual Candidates |
|---|---|
| **Mathematical function** | Function plot with key points & asymptotic/domain markers |
| **Activation / piecewise function** | Plot with labeled behavior, kinks, and open/closed discontinuity markers |
| **Derivative** | Function and tangent visualization |
| **Integral** | Shaded-area visualization |
| **Optimization** | Loss curve, contour plot, or surface illustration |
| **Classification boundary** | Equal-aspect geometric scatter plot with separating regions & normal vector |
| **Vector operation** | Geometric vector diagram (components, sum, projection, orthogonality) |
| **Matrix transformation** | Before-and-after geometric representation |
| **Algorithm** | Complete flowchart (`mermaid` or static `.svg`), state trace, or step diagram |
| **Iterative process** | Progress chart, sequential before/after panels, or compact state-summary table |
| **Architecture** | Labeled component diagram (`mermaid` or static `.svg` or verified diagram) |
| **Data flow** | Directed flow diagram |
| **Hierarchical structure** | Tree diagram |
| **Graph algorithm** | Labeled graph paired with traversal sequence |
| **Statistical distribution** | Distribution plot with center, spread, or tail markers |
| **Probability** | Probability tree or distribution |
| **Physical mechanism** | Labeled scientific schematic |
| **Circuit** | Circuit diagram with sign and component labels |
| **Comparison** | Side-by-side illustration or compact overview table |
| **Historical context** | Relevant verified historical photograph, when educationally useful |
| **Temporal process** | Timeline or sequence diagram |
| **Mathematical proof** | Conceptual or geometric diagram when geometry supports the proof |

### Four-Tier Visual Priority Classification

Assign every candidate a priority inside the internal `visual_plan` ([adaptive-engine.md](adaptive-engine.md)):
- **`essential`:** Absence significantly weakens understanding of a central concept (e.g., linear decision boundary geometry, XOR non-separability, attention dataflow, electric field lines, tree traversal). Must be fulfilled or explicitly disclosed if blocked.
- **`high_value`:** Substantially improves comprehension (e.g., convergence curves, algorithm flowcharts, regularization geometry, function comparisons).
- **`optional`:** Provides supplementary context (e.g., historical photographs, secondary analogies).
- **`unnecessary`:** Adds decoration, redundancy, or distraction without improving learning — **do not create or embed**.

## 2. Intelligent Source Selection, Notation Alignment & Provenance

Select the visual source contextually (not blindly forcing external web images over topic-specific diagrams, nor forcing drawings when a real photograph is needed):

1. **Supplied source figure:** Preserve clear diagrams/plots from the user's supplied material (`M2` / source-grounded notes) when permitted.
2. **Deterministic, mathematically verified static `.svg`:** Preferred for geometric boundaries, function/activation/loss plots, vector/matrix geometry, and exact worked-example state panels because it uses the note's exact symbols, dataset points, and color semantics.
3. **Native Obsidian `mermaid`:** Preferred for complete conditional algorithms/flowcharts, architectures, data flows, trees, sequences, and timelines when the target renderer supports Mermaid (fall back to deterministic `.svg` or a structured trace/table when unsupported).
4. **Verified existing educational web image:** Preferred for historical photographs, real-world scientific imagery/microscopy/apparatus, or authoritative published schematics across reputable sources (Wikimedia Commons, OpenStax, university resources, official docs) within `source_permissions`.
5. **Clear prose, mathematics, Markdown tables, or numerical/state traces:** Used when a table communicates a scaling law more cleanly than a redundant figure, or as an honest fallback when visual creation/retrieval is unavailable or prohibited under `strict` mode.

### Notation-Matching & Provenance Rules
- **Canonical notation alignment:** Topic-specific `.svg` and `mermaid` visuals must use the note's exact variable names, class labels, dataset coordinates, sign conventions, and color semantics (reducing cognitive friction). If an authoritative external image uses different labels (e.g., $i, W, o$ vs. $x, w, \hat{y}$) and remains preferable, retain a concise explicit notation mapping rather than forcing unnecessary replacement.
- **Seven-Category Visual Provenance Taxonomy:** Explicitly distinguish in caption or adjacent text whether a visual is a **(1) `mathematical plot`**, **(2) `conceptual illustration`**, **(3) `verified worked-example visualization`**, **(4) `simulation`**, **(5) `experimental result`**, **(6) `external reference figure`**, or **(7) `historical photograph`**. Never present a conceptual illustration or synthetic example plot as an empirically measured experimental result.
- **Host Capability Awareness:** Before committing to a format in `AUTHOR-4`, verify host support for local `.svg` asset writing, Mermaid rendering, web retrieval, file packaging, and math rendering; pick the best supported path and record any missing capability honestly.

## 3. Technical & Mathematical Accuracy Standards for Diagrams

- **Geometric diagrams (static `.svg`):** Compute exact coordinates from an explicit concrete equation (e.g., boundary intercepts, orthogonal normal vector direction, half-space shading). Whenever perpendicularity, angles, or norms are taught, enforce **equal axis scaling** (`viewBox` unit-to-pixel parity across $x$ and $y$) so perpendicular vectors are visibly perpendicular — never draw a distorted angle and excuse it in prose.
- **Function & loss plots (static `.svg`):** Compute points directly from the exact expression. For discontinuous or piecewise functions (such as step/sign functions), plot disconnected horizontal/curve branches with **explicit open (`○`) and closed (`●`) endpoint markers** at discontinuities — never smooth-connect disconnected branches. Mark corners/kinks (e.g., hinge corners at zero) and preserve tie-breaking or boundary-update distinctions in adjacent prose. Validate formula, axes, ranges, key points, discontinuities, asymptotes, domain restrictions, units, and scaling.
- **Iterative algorithms & flowcharts (`mermaid` / `.svg`):** Represent the **complete** control loop: initialization, epoch/iteration start, sample/item read, prediction/computation, condition check, update vs. keep branch, remaining-items check, **explicit stopping/convergence condition**, and final return. Never emit a flowchart that terminates after one sample or omits its stopping condition. Pair with before/after state diagrams grounded in worked-example numbers where state transitions matter.
- **Theorems & higher-dimensional/augmented concepts:** Never present a simplified 2D geometric diagram as an exact proof or exact representation of higher-dimensional or augmented-vector quantities unless mathematical equivalence is established; label simplified geometry explicitly as *conceptual* or *2D projection*. When a compact numerical table communicates a theorem's scaling relationship (e.g., margin vs. mistake bound) more clearly than an extra figure, prefer the table instead of generating redundant visuals.

## 4. Coherent Visual Design Language, Accessibility & Sizing

Maintain a consistent visual system within each note while respecting discipline conventions:
- **Design consistency:** Harmonize font sizes, label hierarchy, axis styling, line widths, marker sizes, padding, legends/direct labels, and caption formatting across figures in the same note.
- **Semantic color + non-color redundancy:** Keep semantic class/element colors consistent across figures in a note (e.g., consistent positive vs. negative class colors, high-contrast boundary line, directional normal arrow, highlighted mistake marker). **Never rely on color alone:** pair colors with distinct marker shapes (e.g., filled circle vs. hollow square/triangle), line styles (solid vs. dashed), arrows, and direct text labels so figures remain accessible in grayscale and color-vision-deficiency views.
- **Zero decorative clutter:** Prohibit unnecessary gradients, drop shadows, decorative icons, artificial 3D effects, overly thick borders, unrelated background art, and excessive colors.
- **Light & dark theme compatibility:** Ensure all SVG labels, axes, gridlines, and strokes maintain strong contrast in both light and dark Obsidian themes (e.g., a clean high-contrast light figure surface with crisp border and dark text, or verified theme-safe strokes — never assume transparent backgrounds automatically remain readable in dark mode without checking label and line contrast).
- **Responsive complexity-based sizing:** Choose dimensions from diagram complexity, aspect ratio, label density, target reading width, and minimum readable text size — never shrinking a diagram until labels become illegible:

| Complexity Tier | Typical Use | Preferred Obsidian Width |
|---|---|---|
| **Compact** | Simple conceptual illustrations or small single-curve plots | `350`–`450` |
| **Medium** | Ordinary function plots, flowcharts, and 2D geometric diagrams | `550`–`650` |
| **Large** | Multi-branch architectures, detailed schematics, or multi-panel state traces | `700`–`800` |
| **Full readable width** | Wide comparative panels or complex timelines | `850`+ (constrained to pane width) |

*(Note: Setting `![[assets/<name>.png|600]]` or `|600` controls display width in Obsidian without CSS; avoid raw HTML centering hacks unless scoped CSS is explicitly configured.)*

## 5. Figure Placement, Captions, Alt Text & 9-Point Asset Integrity Gate

Follow this 7-step integration sequence separated by single blank lines:
1. Introduce the concept and establish minimum context.
2. State what the learner should observe.
3. Present the visual (`![Descriptive alt text](assets/<name>.svg)` or `![[assets/<name>.png|600]]` or `mermaid` block).
4. Provide a **concise 1-sentence identifying caption** (`*Figure 1. Geometric interpretation of a linear decision boundary.*`) — never a miniature essay duplicated in the next paragraph.
5. Follow immediately with prose interpretation decoding axes, vectors, nodes, or curves into the note's variables and equations, stating provenance and what the figure does not prove.
6. Continue with mathematical or technical detail.
7. Provide ordinary-Markdown attribution and license (`Source: Exact Source Page Title — [Title](<verified-url>). License/attribution: <verified info>.`) for external or adapted figures.

**Accessible Alternative Text:** Every image embed supporting alt text must include an informative description of the visible relationships (`![Linear decision boundary separating positive and negative samples, with perpendicular weight vector](assets/boundary.svg)` — never bare `![Diagram](...)`). When using Obsidian `![[...]]` syntax, provide an adjacent descriptive sentence.

### Nine-Point Asset Integrity & Completeness Checklist

Verify every referenced local `.svg` or raster asset before final delivery (and preserve all preexisting user files):
1. File exists on disk at the target location.
2. Relative path from the note resolves cleanly (`assets/<filename>`).
3. Exact case-sensitive filename matches the Markdown embed.
4. File is readable.
5. Extension and format are supported (`.svg`, `.png`, `.jpg`, `.jpeg`, `.webp`).
6. File is non-empty and uncorrupted (valid `<svg ... viewBox="...">` XML root for `.svg`).
7. Intrinsic dimensions and aspect ratio are appropriate and labels are legible.
8. Inspected content matches the intended visual and surrounding prose notation.
9. Attribution and reuse rights are documented where required.

**No broken embeds:** If a planned asset cannot be generated or retrieved, **never emit a broken image embed or placeholder path** — fall back honestly to prose, tables, or an alternative supported representation and record the gap.

## 6. Fifteen Visual Validation Checks (`V01`–`V15`)

Verify all applicable checks in `AUTHOR-7` (`VERIFY-5`) — never declare mathematical plot correctness solely from file existence:

| ID | Visual Validation Requirement | ID | Visual Validation Requirement |
|---|---|---|---|
| `V01` | Essential visual opportunities evaluated | `V09` | Visual labels & text remain readable at display size |
| `V02` | Each selected visual serves a clear educational purpose | `V10` | All referenced local assets exist & pass 9-point integrity |
| `V03` | Diagram symbols/labels match surrounding prose notation | `V11` | Image dimensions & aspect ratios match complexity/geometry |
| `V04` | Mathematical plots match formulas, discontinuities & domains | `V12` | Attribution & licensing are valid where required |
| `V05` | Worked-example plots match exact example data | `V13` | Redundant decorative visuals are avoided |
| `V06` | Conceptual illustrations are distinguished from empirical data | `V14` | Renderer support (`mermaid`/`svg`) verified or fallback logged |
| `V07` | Figures appear immediately beside relevant explanations | `V15` | Responsive & light/dark readability checked or marked unverified |
| `V08` | Captions are concise, distinct from interpretation prose | | |
