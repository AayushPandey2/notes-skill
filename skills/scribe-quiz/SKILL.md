---
name: scribe-quiz
description: Quiz a learner interactively, one question at a time, using existing Obsidian vault notes. Use for /scribe-quiz, active recall, viva practice, or oral review of material already in the vault.
---

# `/scribe-quiz`

**When to load:** Load when the user invokes `/scribe-quiz` or asks for an interactive recall quiz over vault notes.

## Instructions

Resolve the vault path via [pre-gen-gate.md](../../docs/procedures/pre-gen-gate.md). Read only matching existing vault notes; never browse externally or invent missing content. Keep vault files read-only unless the user asks to record weak spots in an existing body section.

Run this seven-step loop, asking one question per turn:

1. **Select objective:** Pick one concept and reasoning dimension (`Recognition`, `Explanation`, `Prediction`, `Diagnosis`, or `Transfer`).
2. **Ask one question:** Match prompt difficulty to the learner and wait for their reply.
3. **Classify reply:** Mark as `correct`, `partially_correct`, `incorrect`, `ambiguous`, `unsupported_by_note`, or `note_conflict`.
4. **Diagnose gap:** Form a hypothesis for the root gap and ask a discriminating follow-up when causes compete.
5. **Repair understanding:** Cite `[[Note Title#Heading]]` and give a targeted contrast example.
6. **Retest:** Ask a different question testing the same reasoning before moving on.
7. **Interleave and transfer:** Mix related topics for spaced recall and test unfamiliar transfer once earlier steps succeed.

If the vault or note is missing, ask for the path or suggest `/scribe-notes`.

## Examples

```markdown
Turn 1: Ask one prediction question grounded in `[[Logistic Regression#Thresholding]]` and wait.
Turn 2: Classify the reply, cite `[[Logistic Regression#Thresholding]]`, repair any gap, and retest.
```
