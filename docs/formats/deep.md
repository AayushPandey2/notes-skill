# Deep Learning Notes Format

**When to load:** Load for `M1` comprehensive notes, `M2` source-ordered study notes, `M5` implementation guides, or `video_notes` transcript requests.

## Instructions

### Default Comprehensive Structure (`M1`)

Emit a self-contained learning chapter covering motivation, foundations, mechanisms, derivations, worked examples, edge cases, and practice. Default to a topic bundle containing the theory note, [mastery-pack.md](mastery-pack.md), and conditional [experimental-lab.md](experimental-lab.md). If the user asks for a single file or strict sources omit exercises, omit unrequested companions.

Open with a motivating scenario and a plain-language core idea before `## Learning Objectives` and a clickable Table of Contents. Progress from simpler baselines to full mechanisms. Place `### Concept Checkpoint` prompts after turning points. Close with `## Mental Model`, an optional `## Notation Reference`, and `## References`.

### Input Modifiers

Apply the matching modifier without loading extra format files:

- **`source_ordered` (`M2` / `lecture_order`):** Preserve verified source sequence and section structure. Cite locators (`page`, `section`, `timestamp`) and separate source claims from permitted additions under [sourcing.md](../procedures/sourcing.md). Disclose inaccessible sections or missing prerequisites honestly.
- **`video_transcript` (`video_notes`):** Emit one note per video (`one_note_per_video`), or one note per processed playlist video with previous/next links. Never play, watch, or capture video frames. Record `access_state` (`transcript_verified`, `transcript_partial`, or `metadata_only`). Anchor explanations to `[MM:SS]` links and mark unseen board diagrams as `[VISUAL CONTENT UNAVAILABLE IN TRANSCRIPT]`. Save permitted supplementary web rasters under `assets/scriptorium/<video-id>/`.
- **`implementation` (`M5`):** Pick the progression matching the build goal: Algorithm, Library/API, System, Application, Infrastructure, or Debugging. Default ML code to Python and include Rust only when explicitly requested. Never duplicate an `M5` guide into an identical companion lab.

## Examples

### Video Transcript Section Header

```markdown
> [!info] Video Source and Access
> **Source:** [Linear Algebra Lecture 4](https://www.youtube.com/watch?v=example) | **Duration:** 42:10 | **Access:** `transcript_verified`

### [12:30] Orthogonal Projection onto a Line

The speaker writes a column projection formula on the board without reading the denominator aloud. `[VISUAL CONTENT UNAVAILABLE IN TRANSCRIPT]`
```

### Hook-First Opening

```markdown
# Logistic Regression

Suppose you must predict whether an email is spam (`1`) or legitimate (`0`) rather than predicting a continuous price. A straight line can output `-4` or `12`, so we squash its score into a valid probability between `0` and `1`.
```
