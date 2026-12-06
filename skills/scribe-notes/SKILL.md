---
name: scribe-notes
description: Create or revise Obsidian learning notes from a topic, PDF, article, video transcript, source material, or existing notes. Use for /scribe-notes or any learning-note request.
---

# `/scribe-notes`

**When to load:** Load when the user invokes `/scribe-notes` or requests new or revised learning notes, including video notes.

## Instructions

Read [SKILL.md](../../SKILL.md) for hard invariants and the 10 Golden Rules. Read [router.md](../../router.md) to select the exact format under `docs/formats/` and resolve `source_permissions`.

Run [runtime_pipeline.md](../../core/runtime_pipeline.md) to plan prerequisites, visuals, math, verification, and bounded repair. Load specialist modules in `core/` and `docs/overlays/` only when the resolved format and topic require them.

## Examples

```markdown
/scribe-notes Explain dynamic programming from first principles.
-> Resolve `M1`, load `docs/formats/deep.md`, and run `core/runtime_pipeline.md`.

/scribe-notes https://www.youtube.com/watch?v=example
-> Resolve `video_notes`, load `docs/formats/deep.md` (`video_transcript`), and run `core/runtime_pipeline.md`.
```
