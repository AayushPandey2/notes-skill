# Visuals and Diagram Policy

**When to load:** Load when planning, retrieving, or verifying web raster images or Mermaid diagrams.

## Instructions

Enforce mechanical visual bans via [deny-rules.json](../config/deny-rules.json) and [validate_bundles.py](../evaluations/validate_bundles.py). Allow only verified open-web or source-supplied raster images (`PNG`, `JPEG`, `JPG`, `WebP`) and native Obsidian `mermaid` blocks.

### Multi-Visual Balance and Placement

Include **2 to 7 purposeful visuals inside every single `deep` chapter** when source rules permit visuals. Never count two images across a multi-file series as sufficient. Use 2 to 3 visuals for focused topics, and 4 to 7 for geometric, systems, ML, physics, or engineering chapters.

Never fill this quota with workflow Mermaids alone. Never replace ray diagrams, wavefronts, curves, circuits, energy levels, or geometric plots with text-only Mermaid boxes. Use verified raster images (`PNG`, `JPEG`, `WebP`) for physical, spatial, and curve concepts. Place each visual beside the concept it explains, never bunched in the intro.

### Open-Web Raster Selection and Axis Alignment

Use `image_acquisition_mcp` to search across the full open web (official docs, university courses, textbooks, tutorials, papers, repos). Never restrict queries to Wikipedia or Wikimedia Commons.

Search using specific concept relationships and required labels. Compare 3 to 5 candidates by inspecting each image via `read_file`. If image viewing is unavailable, omit unverified images and log `image_inspection: unavailable_unverified`.

Never embed a local image path that does not exist on disk. Match every web raster strictly to the chapter's exact scope and dimensionality. Never embed a multi-class, 3D, or advanced-variant plot inside an introductory binary or 1D section.

Reject candidates with wrong math, clutter, unreadable labels, watermarks, or invalid binary headers. Match prose axis symbols to printed axis labels, or map them explicitly in the 1-line setup. Add `*Source: [Page Title](url)*`, plus creator and license if stated.

### Mermaid Diagram Rules

Reserve `mermaid` strictly for workflows, states, and decision trees. Check every flowchart chronologically against prose so preprocessing precedes training or execution, and post-hoc tuning follows fitting.

Default to `flowchart TD` for four or more nodes; reserve `flowchart LR` for two or three nodes. Keep labels to 2–5 plain Unicode words without HTML tags or raw ASCII-TeX. Wrap labels with punctuation in double quotes.

Every threshold decision diamond (`>` or `<`) must cover the equality boundary (`=`) explicitly. Use three branches (`>`, `=`, `<`) or exact pairs (`>=` and `<`). Place diagrams after defining all depicted terms.

### Three-Part Framing and Answers

Frame every figure and Mermaid block in three parts:

1. **Setup:** Write a 1-line setup naming what to inspect and any axis-symbol mapping.
2. **Visual and caption:** Show the embed or `mermaid` block with `*Figure N. <Caption>.*` and source link.
3. **Walkthrough and answer:** Explain visible landmarks, ask one observation check on printed labels, and follow immediately with `> [!success]- Answer`.

If web search fails, refine queries, use Mermaid, use tables or equations, write clear prose, and log the gap.

## Examples

### Three-Part Framed Mermaid Diagram

````markdown
Watch how the loop checks termination before updating the index variable.

```mermaid
flowchart TD
    A(["Start: i = 1"]) --> B{"i < n?"}
    B -- "Yes" --> C["Compare a[i] with best"]
    C --> D["Increment i"]
    D --> B
    B -- "No" --> E(["Return best"])
```

*Figure 1. Control flow for the single-pass array maximum scan.*

The loop starts at `1` and tests `i < n` before reading `a[i]`. When `i` reaches `n`, the `No` branch returns `best`. Which branch executes first when `n = 1`?

> [!success]- Answer
> The `No` branch executes immediately because `1 < 1` is false, returning `best` (`a[0]`).
````
