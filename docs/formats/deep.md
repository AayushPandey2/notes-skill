# Deep Learning Notes Format

**When to load:** Load for `M1` comprehensive notes, `M2` source-ordered study notes, `M5` implementation guides, or `video_notes` transcript requests.

## Instructions

### Default Comprehensive Structure (`M1`)

Emit a self-contained learning chapter covering motivation, foundations, mechanisms, derivations, worked examples, edge cases, and practice. Default to a topic bundle containing the theory note and [mastery-pack.md](mastery-pack.md), adding [experimental-lab.md](experimental-lab.md) ONLY on explicit request, with symmetric `Companion Navigation` wikilinks across generated files. If the user asks for a single file or strict sources omit exercises, omit unrequested companions.

Open with a motivating scenario and plain-language core idea before `## Learning Objectives` and a clickable Table of Contents. Follow this **interleaved intuition-first sequence** (never stack three or more formal math sections before the first concrete numerical example):

1. **Prerequisites and Quick Refresh:** Teach every math, probability, derivative, log rule, and domain primitive used later.
2. **The Problem — Why the Baseline Fails:** Dedicate a full section (never one sentence) with numbers and a visual showing the naive failure.
3. **Early Big-Picture Mental Model:** Place the plain-English analogy and where it breaks before formal equations—never only at the bottom.
4. **Core Mechanism, Geometry, and Toy Example:** Teach the forward model and visual. Never stack more than two display definitions without an immediate tiny numerical check.
5. **Base Optimization or Learning Mechanism:** Explain the unmodified base algorithm in plain English before differentiating or writing updates. Trace one base step.
6. **Failure Mode to Upgrade:** Show where the base method fails first. Introduce upgrades (regularization, scaling, stabilization) as the fix, then trace a multi-sample example.
7. **Evaluation, Calibration, and Practical Use:** Cover domain metrics, preprocessing formulas, hyperparameter or convergence behavior, and decision rules.
8. **Complete Runnable Implementation:** Keep all code in one section with syntax notes, validation, edge checks, expected `stdout`, and a 5-to-8-line standard-library equivalent.
9. **Comparisons, Practice, and Recall:** Close with comparisons, failure modes, and `## Practice Exercises`. Match each Learning Objective 1-to-1 across 5 to 8 problems with `> [!success]- Answer`. Verify each exercise tests the exact action verb and task of its Learning Objective. End with the Cheat Card, `## Notation Reference`, and `## References`.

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
# Binary Search on Sorted Arrays

Suppose you must locate one invoice number inside a sorted ledger of one million rows before a customer call ends. Checking rows one by one takes up to a million comparisons, while splitting the remaining range in half finds the entry in twenty steps.
```
