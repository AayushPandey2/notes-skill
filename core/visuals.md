# Visuals and Diagram Policy

**When to load:** Load when planning, retrieving, or verifying web raster images or Mermaid diagrams.

## Instructions

Enforce mechanical visual bans via [deny-rules.json](../config/deny-rules.json) and [validate_bundles.py](../evaluations/validate_bundles.py). Allow only verified open-web or supplied raster images (`PNG`, `JPEG`, `JPG`, `WebP`) and native `mermaid` blocks. Never generate local plots.

### Multi-Visual Balance and Placement

Scale visual density to topic need inside every `deep` chapter—never fill an artificial quota. Use **7 to 12+ purposeful visuals** in visually rich, multi-concept, architectural, physical, or beginner-new chapters. Teach directly through every image.

Each image must explain a distinct new concept, geometry, or aspect; never include two visuals for the same idea. Skip images for pure symbolic topics (such as pure symbolic algebra) when equations and tables explain more clearly, and skip purely biographical portraits that teach no mechanism or historical artifact detail. Never replace ray diagrams, circuits, curves, architectures, or spatial geometry with text-only Mermaid boxes. Place every visual beside the concept it explains, never bunched in the intro.

### Open-Web Raster Selection and Scope Lock

Before searching, write a short Visual Spec. Name 2 to 3 required labels and exact chapter scope (such as 2-class binary, 1D curve, or schematic).

Use `image_acquisition_mcp` across richly labeled sources (OpenStax, d2l.ai, Stanford or MIT OCW, HyperPhysics, LibreTexts, Distill, official docs). Add explicit diagram terms such as `"annotated diagram"`, `"labeled schematic"`, or `"worked illustration"`. Never rely on bare unlabeled Wikipedia thumbnails.

Compare 3 to 5 candidate URLs and inspect top candidates via `read_file` before saving. If viewing is unavailable, omit unverified images and log `image_inspection: unavailable_unverified`.

Never embed a missing local path. Reject wrong-scope, unlabeled, blurry, or watermarked candidates, plus figures showing terminal cases that hide the active mechanism or retain unexplained labels. Inspect every saved image via `read_file` before writing alt text, captions, or prompts. Verify each edge color, region intersection, arrow direction, profiler span, sub-panel exception, and printed label individually—never assume diagram symmetry. Reconcile differing panel indices, caption dates, parameter dimensions, or notation variants inline, and target prompts to cited landmarks. Add `*Source: [Page Title](url)*`, plus creator and license if stated.

### Mermaid Diagram Rules

Reserve `mermaid` strictly for workflows, states, and decision trees. Check flowcharts chronologically so preprocessing precedes execution, and tuning follows fitting. Verify every branch order, loop back-edge termination or `null` guard, compound condition, and exit path verbatim against implemented control flow. Match every diagram state and identifier strictly to the local section's code rather than later modules.

Always use `flowchart TD` for four or more nodes; never use `flowchart LR` with four or more nodes. Use `flowchart LR` only for two or three nodes. Keep labels to 2–5 plain Unicode words without HTML tags or raw ASCII-TeX, use uniform node shapes across sibling leaves, label bypass and return edges explicitly, and limit lateral fan-out so mobile diagrams stay legible (`<= 700px` wide). Wrap labels with punctuation in double quotes.

Every threshold diamond (`>` or `<`) must cover equality (`=`) explicitly. Use three branches (`>`, `=`, `<`) or `>=` and `<`. Keep compound (`and`/`or`) decision conditions mutually exclusive using explicit disqualifiers. In diagnostic decision trees, branch on normalized ratios or state regime preconditions before specialized fixes. Match adjacent prose counts and labels to exact diagram nodes. Place diagrams after defining all depicted terms.

### Three-Part Framing and Answers

Frame every raster figure and Mermaid diagram—including code pipelines—in three parts:

1. **Setup:** Write a 1-line setup naming what to inspect and any axis mapping.
2. **Visual and caption:** Show the embed or `mermaid` block with `*Figure N. <Caption>.*` and source link. Wrap captions in one outer `*...*` pair without breaking italics around inline math.
3. **Walkthrough and answer:** Explain visible landmarks, ask one check strictly on printed landmarks and already-defined identifiers (no forward-referenced IDs), and follow immediately with `> [!success]- Answer`.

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
