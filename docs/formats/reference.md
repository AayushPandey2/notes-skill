# Reference and Synthesis Format

**When to load:** Load for `M3` quick references, `M7` synthesis or comparison notes, and reference or synthesis presets.

## Instructions

Emit a single self-contained Markdown file without companion labs or mastery packs. Omit the Table of Contents on compact cards and short sheets.

### Quick Reference Profiles (`M3`)

Match prose density to the selected preset while preserving exact validity conditions, units, and domain bounds:

| Profile | Word Target | Required Focus |
|---|---|---|
| `atomic_card` | <= 150 | One concept, micro-example, and boundary |
| `quick_reference` (default) | <= 350 | Decision table and 4–6 traps |
| `formula_sheet` | <= 500 | Equations, units, bounds, and derivation links |
| `syntax_reference` | <= 600 | Signatures, types, returns, and error cases |
| `command_reference` | <= 600 | Read-only vs. mutating vs. destructive flags |

Include a compact `If You See | Pick | Fatal Caveat` table (`<= 3` columns) and a `> [!warning]` trap box. Link back to canonical derivations instead of repeating long prose.

### Synthesis and Revision Profiles (`M7`)

For `comparison_guide`, `paper_breakdown`, `quick_summary`, `revision_pack`, or `concept_map`, organize relationships across concepts or sources without inventing claims.

Explain assumptions and trade-offs before comparison tables. When sources disagree, classify the conflict explicitly (notation, assumption, variant, version, contradiction, or open question) instead of blending claims. Use `mermaid` or compact tables to show prerequisite dependencies and analogies with stated limits.

## Examples

### Condition-to-Tool Lookup Table

```markdown
| If You Need | Pick | Fatal Caveat |
|---|---|---|
| Fast class probability | Logistic regression | Fails on non-linearly separable data without features |
| Bounded scalar check | `assert` in `/tmp` | Never ship debug assertions as input validation |
```

### Reference Trap Callout

```markdown
> [!warning] High-Yield Traps
> - *Calling `sizeof(ptr)` inside a C function* -> Returns pointer size, not array length.
> - *Treating p-value as $P(H_0 \mid \text{data})$* -> It assumes $H_0$ is true first.
```
