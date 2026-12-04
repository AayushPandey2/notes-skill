# Companion Cheatsheet & Interview / Viva Pack

Emit this sibling file (`<note stem> - Cheatsheet & Interview Q&A.md`) only when `mastery_pack` is in the resolved `artifact_plan` ([adaptive-engine.md](adaptive-engine.md)), governed by [master-registry.yaml](../../dispatch/master-registry.yaml) (default for `M1`/`M2` unless overridden). Paired with [math_gates.md](../../../core/math_gates.md) and [mastery-design.md](mastery-design.md), this contract is self-sufficient for `mastery_pack`—do **not** load `quick-reference.md` or `worked-solutions.md` unless explicitly requested. Link reciprocally, match [properties-policy.md](../../properties/properties-policy.md), and keep notation/source limits identical across included artifacts.

## Required Structure of the Cheatsheet & Interview Pack (Subject-Adaptive)

Open with line-1 YAML frontmatter matching the active profile, a discipline-appropriate H1 (`# <Topic> — Cheat Sheet, Interview Q&A & Practice` for technical/engineering topics, or `# <Topic> — Reference Sheet, Viva & Critical Thinking Pack` for humanities/natural sciences), and a concise navigation callout linking `[[<Parent Note>]]` and `[[<Parent Note> - Experimental Lab]]` (only linking existing/generated files). Do **not** duplicate long prose derivations from the parent note; keep the reference sheet scannable and the question bank self-testing; model answers retain full examination depth.

### Section 1 — Subject-Adaptive Reference & Formula / Rule Sheet
| Subject | Reference Sheet Focus | Applied Problems Focus |
|---|---|---|
| **ML / DL / GenAI** | Objectives, architectures, gradients/updates, evaluation & stability | Model calculations, metric trade-offs & failure diagnosis |
| **DSA / Programming** | Invariants, complexity, APIs, memory/state rules | Tracing, correctness proofs & debugging |
| **Full-Stack / Systems** | Protocols, APIs, request lifecycle, schemas, design rules | System design, request tracing & debugging |
| **Cybersecurity** | Security properties, trust boundaries, defensive controls | Root-cause analysis & defensive verification |
| **Electrical** | Circuit laws, component models, transfer & timing rules | Circuit calculations, transient/AC analysis & fault diagnosis |
| **Mathematics / Stats** | Definitions, theorems, identities, conditions & cues | Proofs, calculations & assumption checks |
| **Physics / Chemistry** | Governing laws, units, reaction/equilibrium conditions | Physical modeling, stoichiometry & validity checks |
| **Biology** | Structures, pathways, regulation & experimental models | Mechanism tracing, data interpretation & disruption analysis |
| **History / Humanities** | Chronology, key actors/concepts, arguments & interpretations | Primary-source evaluation, argument critique & comparison |

- **Task-Oriented CS & Programming Reference Rules:** Organize programming cheat sheets by **tasks the learner wants to perform** (creating types, initializing, accessing, modifying, passing to functions, managing memory, debugging) rather than abstract terminology alone. Include:
  - Compact reference tables (split wide tables for narrow-screen readability, e.g., `Construct | Syntax | Purpose` paired with `Task | Minimal Example | Common Mistake`, or up to 5 compact columns `Construct | Syntax | Purpose | Example | Common Mistake` where lines stay short).
  - Concise **question-recognition cues** ("If the problem asks X -> use Y") and **high-value debugging reminders** (compiler flags, common runtime symptoms, UB traps).
  - **Cross-Document Consistency & Anti-Compensation Rule:** Never introduce essential beginner syntax or concepts for the first time in the cheat sheet, never test constructs/APIs in Q&A or Applied Problems (`memcpy`, `const` pointer placement, linked-list traversal) that were not taught visibly in the Main Theory Note, never contradict the main note's language standard, defensive checks, conventions, examples, or outputs, and never duplicate long prose explanations from the main note.
- Present table-friendly quantitative/formal rules in two-column `Concept | Formula / Rule` tables (using `$...$` inline math, escaping literal text pipes as `\|` while using `\lvert`/`\lVert`/`\mid` for table math per [math_gates.md](../../../core/math_gates.md), and stating units/conditions).
- Display multi-line reasoning in separate-line `$$...$$` blocks. Link to canonical derivations in compact references and show needed transformations directly inside worked answers ([math_gates.md](../../../core/math_gates.md)).

### Section 2 — Tiered Interview / Viva Questions & Answers (Tap-to-Reveal)
Before drafting, build an internal `assessment_plan` inside the existing request plan. For each essential concept/practical family record objective, parent teaching anchor, relevant category, priority with reason, difficulty/prerequisites, item IDs, expected answer form and verification. Cover every significant objective and question family; identify gaps before generation. For each family name the observable operation and required scope of the answer: evaluating one supplied assignment does not assess constructing a complete truth table, and one forward calculation does not assess carrying learned state across updates. Credit coverage only when an actual question requires the target operation, not merely when its category label appears in the plan. In computational mathematics, retain the parent chapter’s technique-family granularity: a question naming when to use a technique is not a solving question using it. Every essential in-scope solving family needs independent execution evidence in an item or a genuinely mixed problem whose solution uses that family; do not hide missing families inside a broad “integration methods” category. Ten mastery dimensions are candidate evidence types, never equal quotas or compulsory categories.

| Domain | Prioritize when relevant |
|---|---|
| Programming / CS | Syntax, code writing, output prediction, tracing, debugging, implementations, conceptual distinctions |
| Mathematics | Method selection, numericals, formula applications, proofs, derivations, counterexamples, mixed examination questions |
| Physics / ECE | Laws, derivations, numericals, diagrams, circuit/waveform analysis, experiment design and applications |
| AI / ML | Mechanisms, manual mathematics, implementations, evaluation, training/inference behavior, failure diagnosis |
| Cybersecurity / systems | Trust boundaries, protocol/log interpretation, defensive configuration, scenario analysis, mitigation trade-offs |
| Humanities / philosophy | Structured arguments, evidence interpretation, comparisons, objections, critical reasoning and descriptive answers |
| Other applied subjects | Discipline-native calculations, data interpretation, methods, design and case analysis |

Choose question quantity from breadth, essential families, intended outcomes and reliable examination formats. There is no default total or fixed practice-problem count. Independently choose beginner, intermediate and advanced allocations from prerequisite depth and actual reasoning demands; do not enforce equal tiers or fixed percentages. Omit empty tiers and compute headings/ranges from actual item IDs. Use short/long answers, numericals, derivations, code and scenarios only where relevant. State marks-based expectations only when reliable syllabus/exam information is supplied or verified; otherwise describe demand without inventing marks. Reject paraphrase duplicates unless variation adds a distinct method, boundary or difficulty. Reconcile final items with the plan and audit via [companion-rubrics.md](../review/companion-rubrics.md).

**Mandatory Collapsible Answer Rule:** Quote **every** interior line inside `> [!success]- Answer` (including blank lines and `$$...$$` blocks with `>`) and leave an unquoted blank line before the next question:

````markdown
**Q<k>. <Clear, specific interview or viva question>**

> [!success]- Answer
> <Direct, technically precise answer with intuition, equations, or edge-case reasoning.>
````

### Section 3 — Applied Practice Problems with Worked Solutions (Tap-to-Reveal)
Provide a coverage-driven selection of domain-appropriate applied problems when source permissions permit (under `strict` source mode, include only problems supported by the supplied material rather than inventing outside exercises—matching the Applied Problems Focus table above; never force ML loss/threshold templates onto unrelated disciplines):
- **Applied Practice Problems:** State **Given / Context** (including any custom struct/class/schema definition referenced by the problem so the prompt is independently compilable and self-contained) and exact task visibly under `### Problem <k>: <Title>`.
- Place the complete step-by-step reasoning, final result (boxed when numeric), and independent verification check inside `> [!success]- Solution`.

*Review against [verification-checklist.md](../review/verification-checklist.md) for collapsed `> [!success]-` prefixes, quoted interior lines, compatible delimiters, and notation alignment.*

## Professional Model Answers

Answer depth follows the question's demand, never the reference sheet's compression. A definition may be brief; a multi-step problem cannot be reduced to a final number or solution outline. Put all consequential working inside the complete collapsed answer and quote every interior line, including code fences, blank lines and math delimiters.

- **Numerical:** givens, unknowns, law/formula with validity conditions, substitutions, justified intermediate calculations, units, rounding, clear final answer and an independent substitution/dimensional/limiting check.
- **Theory:** precise definitions, governing principles, causal explanation, relevant example and necessary diagram explained where used.
- **Programming:** problem approach and algorithm, complete correct code in the requested language, execution explanation/trace, expected output and applicable time/space complexity with assumptions. Execute safe standalone answers when available under the lab integrity rules; label predicted versus observed output honestly.
- **Proof/derivation:** hypotheses, domains, justified transformations or logical steps, conclusion and boundary/counterexample checks. Never circular verification.
- **Descriptive/analytical:** coherent claim, reasoning with relevant evidence, competing interpretation or objection when asked, and a complete conclusion. Do not manufacture citations or evidence.

Assess unseen independent application; recognition cues belong in the reference or revealed solution when a visible cue would give away the assessed method. Diagrams, aligned calculations, readable tables and syntax-highlighted code follow canonical math/visual policies; no SVG or generated plots. Never hide essential parent-note teaching only in answers.
