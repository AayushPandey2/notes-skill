# Vault Revision and Wikilink Policy

**When to load:** Load when revising existing notes, linking multi-artifact bundles, or writing `[[Wikilinks]]`.

## Instructions

### Four Link Cases

Classify every link target before writing:

1. **Existing note:** Emit `[[Exact Filename|Title]]` only after verifying the file exists. Use path-qualified links if duplicate filenames exist.
2. **Bundle companion:** Emit reciprocal links only for companions that pass review and save to disk. Remove stale companion links if a write fails.
3. **Planned future topic:** Write plain text or list it in `nexttopics` metadata. Never emit dead wikilinks to nonexistent files.
4. **Requested placeholder:** Emit unresolved wikilinks only when the user explicitly requests Obsidian placeholder links.

Keep `requires` prerequisite links acyclic (DAG). Feedback cycles and bidirectional comparison links remain permitted.

### Safe Incremental Updates

Read the existing note before editing. Preserve custom user sections, custom YAML properties, user tags, and `created` timestamps. Update `updated` only when content changes.

Tag each revision by cause: factual error, clearer explanation, notation fix, API update, or scope expansion. Propagate equation or symbol changes across linked companions.

## Examples

### Reciprocal Companion Callout

```markdown
> [!info] Companion Notes
> Lab: [[Linear Regression - Experimental Lab]] | Mastery: [[Linear Regression - Cheatsheet & Interview Q&A]]
```
