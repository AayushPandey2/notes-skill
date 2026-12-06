# Visuals and Diagram Policy

**When to load:** Load when planning, retrieving, or verifying web raster images or Mermaid diagrams.

## Instructions

Enforce all mechanical visual bans via [deny-rules.json](../config/deny-rules.json) and [validate_bundles.py](../evaluations/validate_bundles.py). Allow only verified open-web or source-supplied raster images (`PNG`, `JPEG`, `JPG`, `WebP`) and native Obsidian `mermaid` blocks.

### Multi-Visual Target and Placement

Include **2 to 7 purposeful visuals per `deep` note** when source rules permit visuals. Use 2 to 3 visuals for focused or proof-heavy topics. Use 4 to 7 visuals for geometric, systems, ML, physics, or engineering chapters.

Place each visual beside the exact concept it explains across the whole chapter. Never cluster all visuals only in the introduction.

### Open-Web Raster Selection

Use `image_acquisition_mcp` to search across the full open web, including official docs, university courses, textbooks, tutorials, papers, and repos. Never restrict queries to Wikipedia or Wikimedia Commons.

Search using specific concept relationships, required labels, and exclusions rather than broad titles. Compare 3 to 5 candidates by inspecting each actual image via `read_file`. If image viewing is unavailable, omit unverified images and log `image_inspection: unavailable_unverified`.

Reject candidates showing wrong math, premature clutter, unreadable labels, watermarks, or invalid binary headers. Verify PNG, JPEG, or WebP magic bytes and save accepted files under `assets/`. Add compact attribution: `*Source: [Page Title](url)*`, plus creator and license if stated.

### Mermaid Diagram Rules

Use `mermaid` for workflows, architectures, state transitions, and timelines. Use verified web rasters for continuous curves, coordinate geometry, circuits, and physical figures.

Default to `flowchart TD` for four or more nodes. Reserve `flowchart LR` for two or three nodes. Keep node labels to 2–5 plain Unicode words without HTML tags or raw ASCII-TeX. Wrap labels containing punctuation in double quotes, such as `A["Step 1: Compute Loss"]`.

Give every `{Decision?}` diamond at least two labeled outgoing branches. Place diagrams after prose defines all depicted terms.

### Three-Part Framing and Fallback

Frame every figure and Mermaid block in three parts:

1. **Setup:** Write a 1-line setup telling the learner what to inspect.
2. **Visual and caption:** Show the embed or `mermaid` block with `*Figure N. <Caption>.*` and source link.
3. **Walkthrough:** Explain visible landmarks and ask one check question using printed labels only.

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

The loop starts at index `1` and tests `i < n` before reading `a[i]`. When `i` reaches `n`, the `No` branch exits and returns `best`. Which branch executes first when `n = 1`?
````
