# Visuals and Diagram Policy

**When to load:** Load when planning, retrieving, or verifying web raster images or Mermaid diagrams.

## Instructions

Enforce all mechanical visual bans via [deny-rules.json](../config/deny-rules.json) and [validate_bundles.py](../evaluations/validate_bundles.py). Allow only two visual formats in notes:

1. Verified open-web or source-supplied raster images (`PNG`, `JPEG`, `JPG`, `WebP`).
2. Native Obsidian `mermaid` blocks.

### Open-Web Raster Selection

Use `image_acquisition_mcp` to search across the full open web, including official documentation, university courses, textbooks, tutorials, and repositories. Never restrict queries to Wikipedia or Wikimedia Commons.

Search using specific concept relationships, required labels, and exclusions rather than broad topic titles. Compare 3 to 5 candidates by inspecting each actual image file via `read_file`. If the host cannot view images, omit unverified web images and record `image_inspection: unavailable_unverified`.

Reject candidates that show wrong math, premature clutter, unreadable labels, watermarks, or invalid binary headers. Verify PNG, JPEG, or WebP magic bytes and save accepted images under `assets/`. Add clean attribution: `*Source: [Page Title](url)*`, plus creator and license if stated.

### Mermaid Diagram Rules

Use `mermaid` for workflows, architectures, state transitions, and timelines. Use verified web rasters for continuous curves, coordinate geometry, circuits, and physical figures.

Default to `flowchart TD` when a diagram has four or more nodes. Reserve `flowchart LR` for two or three nodes. Keep node labels between 2 and 5 words in plain Unicode without HTML tags or raw ASCII-TeX. Wrap labels containing punctuation in double quotes, such as `A["Step 1: Compute Loss"]`.

Give every `{Decision?}` diamond at least two labeled outgoing branches. Place diagrams after prose defines every variable and state shown.

### Three-Part Framing and Fallback

Frame every figure and Mermaid block in three parts:

1. **Setup:** Write one sentence before the visual telling the learner what to watch for.
2. **Visual and caption:** Place the embed or `mermaid` block followed by `*Figure N. <One-sentence caption>.*`.
3. **Walkthrough and check:** Explain visible landmarks matching the exact image, then ask one check question using only printed labels.

If web image retrieval fails, follow this fallback order: refine queries, use Mermaid, use tables or equations, write clear prose, and log the gap.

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
