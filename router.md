# Note Routing

**When to load:** Load only for `/scribe-notes`. Never route `/scribe-doubt`, `/scribe-quiz`, `/scribe-audit`, or `/scribe-setfolder` here.

## Instructions

Resolve the target format directly from the user prompt without asking `"which type of notes?"`. Honor explicit format names and ignore negated phrases such as `"do not make a cheat sheet"`.

Apply source permissions before choosing companions. Strict mode (`R-S0`) forbids outside browsing and omits unprovided companion files.

| Request Intent | Master | Load |
|---|---|---|
| Comprehensive lesson from first principles | `M1` | [deep.md](docs/formats/deep.md) (`none`) |
| Supplied textbook, PDF, or lecture in order | `M2` | [deep.md](docs/formats/deep.md) (`source_ordered`) |
| Implementation, algorithm, API, or system guide | `M5` | [deep.md](docs/formats/deep.md) (`implementation`) |
| Cheat sheet, formula, syntax, command, or card | `M3` | [reference.md](docs/formats/reference.md) |
| Comparison, paper breakdown, summary, or revision | `M7` | [reference.md](docs/formats/reference.md) |
| Worked solutions, practice set, flashcards, or mock exam | `M4` / `M6` | [practice.md](docs/formats/practice.md) |

After selecting the format, run [runtime_pipeline.md](core/runtime_pipeline.md). Check [master-registry.yaml](docs/dispatch/master-registry.yaml) for conditional lab and mastery-pack rules.

## Examples

```markdown
Prompt: "Teach me C pointers from scratch." -> Route `M1` -> Load `docs/formats/deep.md` + `core/runtime_pipeline.md`.
Prompt: "Give me a quick regex syntax cheat sheet." -> Route `M3` -> Load `docs/formats/reference.md` (single artifact).
```
