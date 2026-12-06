# Companion Cheatsheet and Interview Pack

**When to load:** Load when generating `<Topic> - Cheatsheet & Interview Q&A.md` for an `M1` or `M2` bundle. Skip for single-file requests or strict sources without practice permission.

## Instructions

Open with matching YAML frontmatter, `# <Topic> — Cheatsheet & Interview Q&A`, and a navigation callout linking only verified companions (`[[<Topic>]]` and `[[<Topic> - Experimental Lab]]` if emitted). Keep definitions and symbols identical to the parent note. Never duplicate long prose explanations or introduce untaught syntax.

Include three focused sections:

1. **Reference Sheet:** Organize compact tables (`<= 3` columns for prose/mixed, `<= 5` columns for compact symbols) by learner task or domain law. Add short recognition cues (`If asked X -> use Y`) and high-yield traps.
2. **Tiered Interview and Viva Q&A:** Map questions to essential objectives and domain families without fixed question quotas. Omit empty difficulty tiers and compute heading ranges from actual IDs. Place every answer inside a collapsed `> [!success]- Answer` fold with every interior line quoted by `>`.
3. **Applied Practice Problems:** Include at least two distinct, non-duplicated applied problems per covered chapter under `### Problem <k>: <Title>`. Never repeat a worked example already solved in a chapter or lab. Put complete model answers inside `> [!success]- Solution` with givens, units, full traces, proofs, and independent checks.

## Examples

### Collapsed Interview Q&A Item

```markdown
**Q1. Why does the array maximum loop start `best = a[0]` instead of `0`?**

> [!success]- Answer
> Initializing `best = 0` fails when every array element is negative, because `0` stays larger than all elements and returns a value absent from the input.
>
> Initializing `best = a[0]` establishes the invariant that `best` equals the maximum of the scanned prefix `a[0..i]`.
```
