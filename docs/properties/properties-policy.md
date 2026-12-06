# Obsidian Properties, Placement, and Tags

**When to load:** Load for every new note or revision under `/scribe-notes` and `/scribe-ytnotes`.

## Instructions

### Line-1 YAML Profiles

Start every note on line 1 with a `---` YAML block. Preserve custom user properties on updates. Never expose internal planning keys (`source_mode`, `template_id`, `coverage_status`).

- **Comprehensive `M1` collections:** Use these five ordered keys: `id`, `aliases`, `topic`, `tags`, `nexttopics`. Use unique companion IDs (`<slug>-lab`, `<slug>-cheatsheet`, `<slug>-moc`).
- **Standard Profile (`M2`–`M7`, video, single notes):** Include `topic`, `tags`, `master_topic`, `domain`, and `note_type`. Use `deep-notes`, `study-notes`, `quick-reference`, `worked-solutions`, `implementation-guide`, `assessment`, `synthesis-revision`, `video-notes`, `experimental-lab`, `cheatsheet-qa`, `moc`, or `playlist-index`. Add optional `subdomain`, `id`, `aliases`, `nexttopics`, `prerequisites`, `related`, `parent_note`, `source_refs`, `difficulty`, `status`, `created`, or `updated` only when useful.

### Naming and Placement

Name single-topic bundles `<Topic>.md`, `<Topic> - Experimental Lab.md`, and `<Topic> - Cheatsheet & Interview Q&A.md` inside `<Target>/<Topic>/`. Use `00 - Map of Contents.md` and `01 - <Title>.md` for multi-branch collections. Use `Cheatsheets/`, `Practice Sets/`, `Atomic Notes/`, or `comparison/` only for explicit standalone requests.

### Tag Taxonomy

Use lowercase kebab-case tags without `#` prefixes: `topic/`, `subject/`, `domain/`, `master-topic/`, `subdomain/`, `concept/`, `level/`, `skill/`. Never emit `type/` tags or inject unrelated discipline tags.

## Examples

### Five-Key `M1` Frontmatter

```yaml
---
id: logistic-regression-01
aliases:
  - Logistic Regression
topic: Logistic Regression
tags:
  - topic/logistic-regression
  - subject/machine-learning
  - domain/artificial-intelligence
nexttopics:
  - Softmax Regression
---
```
