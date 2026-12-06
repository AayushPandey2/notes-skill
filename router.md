# Note Routing

**When to load:** Load only for `/scribe-notes`. Never route `/scribe-setfolder` here.

## Instructions

Resolve the format and modifier directly from the user prompt without asking `"which type of notes?"`. Honor explicit output requests and ignore negated phrases such as `"do not make a cheat sheet"`.

| Request Intent | Format and Modifier | Companions |
|---|---|---|
| Comprehensive lesson from first principles | [deep.md](docs/formats/deep.md) (`default`) | [mastery-pack.md](docs/formats/mastery-pack.md) + conditional lab |
| Supplied PDF, textbook, or lecture in order | [deep.md](docs/formats/deep.md) (`source_ordered`) | [mastery-pack.md](docs/formats/mastery-pack.md) + conditional lab |
| Video URL, lecture, or transcript | [deep.md](docs/formats/deep.md) (`video_transcript`) | Single note per video |
| Implementation, algorithm, API, or system guide | [deep.md](docs/formats/deep.md) (`implementation`) | Single guide |
| Cheat sheet, reference, comparison, or summary | [reference.md](docs/formats/reference.md) | Single artifact (fast path) |
| Worked solutions, practice set, or mock exam | [practice.md](docs/formats/practice.md) | Single artifact |

### Companions, Overlays, and Overrides

Resolve `R-S0`–`R-I` permissions via [sourcing.md](docs/procedures/sourcing.md) before picking companions. If the user asks for a single file or `R-S0` forbids additions, omit companions.

Include [experimental-lab.md](docs/formats/experimental-lab.md) only when practical objectives exist. Omit labs automatically for conceptual humanities and `implementation` guides.

Classify the topic archetype via [adaptive-focus.md](core/adaptive-focus.md). Load [ece-circuits.md](docs/overlays/ece-circuits.md) for circuits or electronics, and [safety.md](docs/overlays/safety.md) for security or lab topics.

Run [runtime_pipeline.md](core/runtime_pipeline.md) after resolving the route. Check [master-registry.yaml](docs/dispatch/master-registry.yaml) for full registry rules.

## Examples

```markdown
Prompt: "Teach me C pointers from scratch."
-> Format: `docs/formats/deep.md` (`default`) + `mastery-pack.md` + `experimental-lab.md` -> Run `core/runtime_pipeline.md`.

Prompt: "Turn this YouTube lecture transcript into study notes."
-> Format: `docs/formats/deep.md` (`video_transcript`), one note per video -> Run `core/runtime_pipeline.md`.

Prompt: "Give me a concise regex syntax cheat sheet."
-> Format: `docs/formats/reference.md` (`syntax_reference`), single artifact -> Run fast path in `core/runtime_pipeline.md`.
```
