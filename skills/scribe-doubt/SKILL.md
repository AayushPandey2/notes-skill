---
name: scribe-doubt
description: Answer a learner's question strictly from existing Obsidian vault notes with exact wikilink citations. Use for /scribe-doubt or read-only questions about notes already in the user's vault.
---

# `/scribe-doubt`

**When to load:** Load when the user asks a question about notes already inside their Obsidian vault.

## Instructions

Resolve the vault path through [pre-gen-gate.md](../../docs/procedures/pre-gen-gate.md). Search and read relevant vault notes directly.

Answer only what the existing notes support, and cite every substantive claim with `[[Note Title]]` or `[[Note Title#Heading]]`. Output the answer in chat without editing vault files, creating scripts, or browsing externally.

If the vault or answer is missing, state which part is missing without filling gaps from memory.

## Examples

```markdown
/scribe-doubt Why does initialization `best = 0` fail in my C notes?
-> Answer from `[[C Arrays#Finding the Maximum]]` in chat without modifying files.
```
