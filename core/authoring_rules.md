# Authoring and Formatting Rules

**When to load:** Load for every note written or revised under `/scribe-notes`.

## Instructions

### Headings and Navigation

Use one `# Title` heading per note. Use `H2` to `H4` in strict order without skipping levels. Keep headings and callout title lines (`> [!type] Title`) unique, in Title Case, and free of raw `$` math or `__dunder__` tokens.

For long notes, add a clickable Table of Contents below `## Learning Objectives`. Use `[[#Heading]]` wikilinks instead of numbered prose section pointers, and check anchors against final headings.

### Visual Rhythm, Spacing, and Hygiene

Keep explanatory paragraphs to 3–5 lines and under six sentences. Never place two heavy blocks (equations, tables, or callouts) back-to-back without a 1–2 sentence bridge. Remove filler openers such as `"Notice how"` or `"Recall that"`.

Encode files in UTF-8 with LF line endings and one trailing newline. Place one blank line before and after headings, lists, equations, tables, code fences, and callouts. Quote every interior blank line inside callouts with `>`.

Never nest callouts inside another callout (`> > [!`). Keep prompts visibly open in prose or top-level blocks, followed by a sibling `> [!success]- Answer`.

### Unified Callouts, Error Blocks, and Tables

Keep intuition, core results, and declared learning-objective proofs visible. Place optional derivations over 10 lines, secondary proofs, and deep internals inside `> [!example]- Deep Dive: <Title>`.

Use the callout hierarchy consistently. Reserve `[!info]` for definitions, `[!warning]` for traps, `[!example]- Deep Dive:` for optional depth, `[!hint]-` for nudges, and `[!success]-` for solutions.

Place a collapsed `> [!example]- Code Breakdown: <Concise Title>` callout immediately beneath every unfolded programming code block (excluding `mermaid`, `stdout`, and `text` blocks). Explain each key line, parameter, and function, why it exists, and why alternatives were not chosen. Quote every interior line (including blank lines) with `>`. Inside a collapsed `> [!success]- Answer` or `> [!success]- Solution` fold, keep the code block, its verified `stdout`, and a bold `**Code Breakdown:**` bulleted list inside that parent `>` fold so zero answers or spoiler titles leak outside. Follow every unfolded runnable script with its exact verified `stdout` block (verified in `/tmp` without leaking `/tmp` inside notes).

Present inline misconceptions in one 4-part structure:

1. **Wrong belief:** State the common error clearly.
2. **Why it tempts:** Explain the misleading cue.
3. **Why it fails:** Give a concrete counterexample.
4. **Corrected version:** Show the valid rule or code.

Limit all comparison, summary, and prose-plus-formula tables to three columns (`<= 3`). Reserve five columns (`<= 5`) strictly for pure numeric traces or ablation logs. Keep cells short so mobile panes do not clip columns.

### Typography, Internal Hygiene, and Rendering Honesty

Use backticks only for code identifiers, commands, paths, and literal values. Use `$...$` for math variables and numbers. Write currency with ISO codes (`USD 100,000`) or words (`50 billion dollars`)—never use `$` or `\$` for money. Escape parentheses in external URLs as `%28` and `%29`.

Never write internal authoring metadata (`/tmp`, `"verified with python3 in /tmp"`, `"scratch check"`, or rubric IDs) inside student-facing `.md` notes. Scrub all draft trial arithmetic and self-correction markers (`Wait:`, inline `?` guesses) from hints, derivations, and solutions before saving. For iterative clamp-and-redistribute algorithms, label any closed-form ratio strictly for unfrozen items or write the multi-pass rule explicitly. Report verification results and honest rendering status only in chat.

If the learner requests a reflection footer, add a plain Markdown closing section. Include key takeaways, one open question, and verified links.

## Examples

### Four-Part Error Block and Deep Dive

```markdown
> [!failure] Common Mistake: Initializing Maximum to Zero
> **Wrong belief:** Starting `best = 0` finds the maximum of any integer array.
>
> **Why it tempts:** Most starter examples use positive numbers.
>
> **Why it fails:** On `{-7, -2, -9}`, zero stays larger than every element and returns `0`.
>
> **Corrected version:** Initialize `best = a[0]` after confirming `n > 0`.

> [!example]- Deep Dive: Loop Invariant Proof
> Before iteration `i`, `best` equals the maximum of `a[0..i-1]`.
>
> After comparing `a[i] > best`, `best` equals the maximum of `a[0..i]`.
```
