---
name: scribe-ytnotes
description: Create video-grounded Obsidian study notes with verified web visuals from a YouTube video, lecture, transcript, or playlist. Use for /scribe-ytnotes or any video-to-notes request.
---

# `/scribe-ytnotes`

**When to load:** Load when the user invokes `/scribe-ytnotes` or requests study notes from a video or transcript.

## Instructions

Read [SKILL.md](../../SKILL.md) for hard invariants and precedence rules. Load [deep.md](../../docs/formats/deep.md) with the `video_transcript` modifier, and run [runtime_pipeline.md](../../core/runtime_pipeline.md).

Never play, watch, or capture frames from the video. Emit one self-contained note per video unless the user requests another split. Record `access_state`, anchor explanations to `[MM:SS]` timestamps, and mark unseen board diagrams `[VISUAL CONTENT UNAVAILABLE IN TRANSCRIPT]`.

Load [math_gates.md](../../core/math_gates.md) and [visuals.md](../../core/visuals.md) only when the transcript or request needs equations or supplementary web rasters.

## Examples

```markdown
/scribe-ytnotes https://www.youtube.com/watch?v=example
-> Extract transcript, set `access_state`, and follow `docs/formats/deep.md` (`video_transcript`).
```
