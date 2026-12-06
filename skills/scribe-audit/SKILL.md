---
name: scribe-audit
description: Inspect existing Obsidian vault notes read-only across factual, pedagogical, presentation, Scriptorium-conformance, bundle, and currency profiles, proposing targeted repairs without rewriting the vault. Use for /scribe-audit or quality reviews of existing notes.
---

# `/scribe-audit`

**When to load:** Load when the user invokes `/scribe-audit` or requests a read-only quality review of existing vault notes.

## Instructions

Resolve the target vault or supplied draft via [pre-gen-gate.md](../../docs/procedures/pre-gen-gate.md). Read [review.md](../../docs/procedures/review.md) for the semantic checks, companion rubrics (`COMP-001`), and read-only report contract.

Browse outside the vault only when the user explicitly permits external checks. Inspect referenced local images visually before judging them, and never execute untrusted vault code on the host.

Evaluate applicable profiles without penalizing non-Scriptorium notes: **Factual**, **Pedagogical**, **Presentation**, **Scriptorium conformance**, **Bundle**, and **Currency**. Apply **Scriptorium conformance** only to native Scriptorium notes. Report findings by severity (`critical`, `major`, `moderate`, `minor`) and confidence (`confirmed`, `suspected`, `unverifiable`), keeping all vault files unchanged until approved.

## Examples

```markdown
/scribe-audit Review my Gradient Descent notes read-only.
-> Output outcome (`accepted` / `repair_required` / `blocked`) and severity-ranked findings with exact `[[Note#Heading]]` locators.
```
