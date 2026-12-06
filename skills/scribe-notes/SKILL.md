---
name: scribe-notes
description: Create or revise Obsidian learning notes from a topic, PDF, article, source material, or existing notes. Use for comprehensive notes, study guides, worked solutions, implementation guides, quick references, assessments, and comparisons.
---

# `/scribe-notes`

**When to load:** Load when the user invokes `/scribe-notes` or requests new or revised Obsidian learning notes.

## Instructions

Read [SKILL.md](../../SKILL.md) for hard invariants and precedence rules. Read [router.md](../../router.md) to select the exact format under `docs/formats/` and resolve `source_permissions`.

Run [runtime_pipeline.md](../../core/runtime_pipeline.md) to plan prerequisites, visuals, math, verification, and bounded repair. Load specialist modules in `core/` and `docs/overlays/` only when the resolved format and topic require them.

## Examples

```markdown
/scribe-notes Explain dynamic programming from first principles.
-> Resolve `M1`, load `docs/formats/deep.md`, and run `core/runtime_pipeline.md`.
```
