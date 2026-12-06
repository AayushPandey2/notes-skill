# Reference Index

**When to load:** Load when locating a Scriptorium format, overlay, procedure, or registry file.

## Instructions

Load only the modules required by the resolved command and topic archetype. Read [master-registry.yaml](dispatch/master-registry.yaml) and [policy-registry.yaml](dispatch/policy-registry.yaml) when resolving ambiguous routes.

| Category | Path | Purpose |
|---|---|---|
| Core | [runtime_pipeline.md](../core/runtime_pipeline.md) | Authoring lifecycle and fallbacks |
| Core | [authoring_rules.md](../core/authoring_rules.md) | Headings, callouts, tables, and hygiene |
| Core | [teaching_core.md](../core/teaching_core.md) | Prerequisites, depth, and checkpoints |
| Core | [math_gates.md](../core/math_gates.md) | Equations, derivations, and checks |
| Core | [visuals.md](../core/visuals.md) | Web rasters, Mermaid, and framing |
| Core | [adaptive-focus.md](../core/adaptive-focus.md) | Four archetypes and 15 CS gates |
| Format | [deep.md](formats/deep.md) | Deep notes, source-ordered, video, implementation |
| Format | [reference.md](formats/reference.md) | Quick reference and synthesis notes |
| Format | [practice.md](formats/practice.md) | Worked solutions and static assessments |
| Format | [experimental-lab.md](formats/experimental-lab.md) | Practical lab companion contract |
| Format | [mastery-pack.md](formats/mastery-pack.md) | Cheatsheet and interview Q&A pack |
| Overlay | [ece-circuits.md](overlays/ece-circuits.md) | Passive sign convention and op-amps |
| Overlay | [safety.md](overlays/safety.md) | Defensive security and lab safety |
| Procedure | [sourcing.md](procedures/sourcing.md) | Source modes `R-S0`–`R-R` and claims |
| Procedure | [review.md](procedures/review.md) | Semantic checks, `COMP-001`, and audits |
| Procedure | [pre-gen-gate.md](procedures/pre-gen-gate.md) | Vault resolution and fallback delivery |
| Procedure | [revision-and-linking.md](procedures/revision-and-linking.md) | Safe updates and wikilink hygiene |
| Metadata | [properties-policy.md](properties/properties-policy.md) | YAML profiles, filenames, and tags |
| Rules | [deny-rules.json](../config/deny-rules.json) | Mechanical SVG and plugin bans |

## Examples

```markdown
Load path for a math comprehensive request: `SKILL.md` -> `router.md` -> `docs/formats/deep.md` -> `core/runtime_pipeline.md` -> `core/math_gates.md`.
```
