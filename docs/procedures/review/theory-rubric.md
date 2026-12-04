# Canonical Theory Quality Rubric (`RUB-001`)

*Authoritative 100-point theory quality rubric used across `AUTHOR-7` (`VERIFY-5` in [verification-checklist.md](verification-checklist.md)) and `/scribe-audit` ([skills/scribe-audit/SKILL.md](../../../skills/scribe-audit/SKILL.md)). Apply criteria proportionally to the intended artifact (`M1`–`M7`, `video_notes`, or strict-source note) rather than penalizing material intentionally excluded by `artifact_plan` or `source_policy`.*

For Experimental Labs and mastery/assessment artifacts, use the separate domain-adaptive [companion rubrics](companion-rubrics.md) (COMP-001); never inherit the parent theory score. Shared source, safety, math, visual and formatting gates remain active.

## 1. Evidence, Honesty & Scoring Coverage

Every score requires **citing concrete output passages** or observed rendering/execution evidence. Author self-attestation (e.g., *"I verified this checklist"*) never counts as passing evidence.

- **Scoring-Coverage Rule:** If any aspect of a dimension (such as live Obsidian desktop/mobile rendering or light/dark theme contrast) cannot be inspected in the current environment, mark that layer `unverified`, never award an unsupported full score for uninspected behavior, and never silently redistribute unverified weights to inflate the score—report `scoring_coverage` alongside the score.
- **Proportional Applicability:** Exclude genuinely inapplicable dimensions only when outside the topic or resolved format (e.g., `Image selection and visual teaching` when external visuals and diagrams are explicitly prohibited under `strict` source bounds), and normalize remaining weights proportionally—never mark visual teaching, syntax, or formula explanations inapplicable on a topic that uses or needs them.

## 2. Unified 100-Point Weighted Quality Rubric

| Evaluation Dimension | Weight | Pass & Excellence Standard (Cite Supporting Evidence) | Critical Failure Trigger |
|---|---:|---|---|
| **Visual design and formatting** | 15 | Clean heading hierarchy (`H1`–`H4`), consistent Title Case and numbering, purposeful whitespace, compact scannable tables (`<= 5` cols), restrained structured callouts, valid Obsidian navigation/TOC, and clean desktop/mobile rendering | Broken Markdown/YAML/tables/callouts, unreadable overflow across viewports, or unverified rendering claims |
| **Beginner friendliness** | 15 | Assumes zero unstated prior knowledge; establishes plain-language intuition before terminology, unpacks every technical term/abbreviation/symbol at first use, and avoids jargon cliffs or hidden essential folds | Analogy-to-formalism cliff, undefined technical terms/symbols used visibly, or essential reasoning hidden in collapsed folds |
| **Teaching flow and prerequisite ordering** | 15 | Ordered strictly by prerequisite dependencies (simpler baseline before upgrade, concrete before abstract); zero forward references across prose, tables, or diagrams; natural transitions connecting concepts | Forward-reference dependency inversion or missing essential prerequisite |
| **Conceptual clarity and technical accuracy** | 10 | Accurate definitions, theorems, equations, library semantics, bounds, and causal *why* explanations; distinguishes empirical tendencies from monotonic guarantees and verified runs from static review | Any factual, scientific, mathematical, or semantic error, or fabricated output/citation |
| **Syntax and formula explanations** | 10 | Explains every unfamiliar programming construct (general syntax, tokens, parameters, returns, behavior) and every mathematical formula (purpose, variables, assumptions, conditions, aligned step-by-step derivations, consistent rounding `= ` vs. `\approx`) before use | **Unexplained syntax, command, operator, API, formula, or symbol** used in prose, code, traces, or exercises |
| **Practical examples and applications** | 10 | Minimal-to-realistic progressive worked examples, verified execution/arithmetic traces, expected outputs, alternative approaches, common errors/misconceptions, and independent practice with hints before solutions | Unverified wrong trace/output, missing worked progression, or exercises requiring untaught constructs |
| **Domain-specific teaching effectiveness** | 10 | Teaching sequence and theory-to-practice balance match the topic's genuine demand (math: problem solving + recognition + checks; CS: syntax-first + traces + debugging; physics/eng: physical laws + units + derivations + experiments; humanities: evidence + causation + interpretation) | Rigid template forcing unrelated domain patterns (e.g., ML templates on humanities or proof-monograph bloat on procedural skills) |
| **Image selection and visual teaching** | 5 | Uses exclusively verified open-web raster images (`PNG`/`JPEG`/`JPG`/`WebP`), supplied raster figures, and concise native Obsidian `mermaid` diagrams (`VIS-001` in [representations.md](../authoring/representations.md)); compares candidates for intuition/clarity; introduces and teaches around every visual | Any standalone `.svg`/`.svgz`, inline/URI/remote SVG, SVG-to-PNG conversion, locally generated plot/PNG, AI image, broken path, missing attribution, or misleading visual |
| **Cognitive load and readability** | 5 | High educational value per reading minute; eliminates filler, repeated definitions, overloaded sentences, and late-section thinning; uses analogies/tables/diagrams only when they simplify understanding | Bloated encyclopedic filler, monotonous text walls, or compressed/rushed late sections |
| **Instruction consistency** | 5 | Zero internal contradictions across prose, equations, tables, diagrams, code, and companion files; honors `source_policy`, safety boundaries, and canonical naming/notation rules | Contradictory definitions, conventions, or notation across sections or artifacts |
| **Total** | **100** | Weighted sum across applicable dimensions with explicit `scoring_coverage` | Any Critical Failure blocks unconditional acceptance regardless of numeric score |

## 3. Acceptance & Excellence Thresholds

- **Excellence / Target Standard:** Overall **`>= 95/100`**, every applicable dimension **`>= 90%`** of its weight (`>= 13.5/15`, `>= 9.0/10`, `>= 4.5/5`), and **0 Critical failures**.
- **Minimum Publication Floor (`M1` / comprehensive):** Overall **`>= 90/100`**, every applicable dimension **`>= 85%`** of its weight (`Conceptual clarity and technical accuracy >= 9.5/10`), and **0 Critical failures**.

### Non-Overrideable Critical Failure Conditions (Automatic Rejection)
Reject unconditional acceptance regardless of aggregate score if **any** of the following is present:
1. **Unexplained syntax, formula, or symbol** (programming token, keyword, operator, API, mathematical variable, or equation used without prior/local introduction).
2. **Factual, mathematical, or semantic error** (including invalid bounds, wrong sign/operator, or empirical tendency stated as a monotonic guarantee).
3. **Missing essential prerequisite** or forward-reference inversion leaving a beginner blocked.
4. **Broken rendering or syntax** (unbalanced fences/LaTeX delimiters, KaTeX/Mermaid parse errors, broken internal links/TOC anchors, unreadable overflow, or broken image paths).
5. **Prohibited visual media** (standalone `.svg`/`.svgz`, inline/data-URI/remote SVG, SVG-to-PNG conversion, locally generated plots/PNGs, AI-generated images, ASCII-art graphs, watermarked stock previews, or fabricated visual provenance/inspection claims).
6. **Hidden core reasoning or unverified claims** (essential concepts or declared-objective proofs buried only inside collapsed folds or companion files; fabricated execution/rendering checks; safety or `source_policy` breach).

## 4. Author Self-Review vs. Independent Evaluation

- **Author Self-Review (`VERIFY-5` runtime check):** Check generated passages against every applicable dimension before saving and disclose honestly when no independent reviewer context evaluated the work.
- **Independent Audit:** Evaluate rendered notes and raw Markdown section-by-section in an isolated reviewer context without author self-attestation, verifying code/math in scratch, citing concrete passages, supplying before-and-after repairs, and never inflating scores.

## 5. Conditional Domain Capability Gates (Pass/Fail Alongside Rubric)

Apply domain-specific pass/fail gates matching the resolved subject ([subject-registry.yaml](../../dispatch/subject-registry.yaml)) alongside the 100-point score:

- **Computer Science & Programming (14 Mandatory Capability Gates):**
  1. **Syntax mastery:** Generic syntax templates (required vs. optional tokens) and token-by-token explanations precede substantial programs.
  2. **Syntax variation coverage:** Essential variations demonstrated individually before combining.
  3. **Prerequisite completeness:** Assumed vs. local syntax separated; zero untaught constructs in examples or exercises.
  4. **Progressive difficulty:** Minimal concrete fragment -> individual operations -> combinations -> complete programs -> advanced extensions.
  5. **Code comprehension:** Every significant unfamiliar line, expression, evaluation order, and API (signature, imports, params, returns, ownership, errors) explained.
  6. **Execution tracing:** Consistent before/after state/memory traces showing how output emerges step by step.
  7. **Error & misconception education:** Inline 5-part error blocks and misconception contrasts (guaranteed diagnostics vs. UB/unspecified separated).
  8. **Debugging ability:** Systematic symptom -> reproduction -> inspection -> root cause -> fix -> retest workflow.
  9. **Problem recognition:** Clear clues connecting problem statements to constructs or algorithms.
  10. **Method selection:** Decision guide explaining when to choose each construct or approach.
  11. **Alternative approaches:** Meaningful trade-off comparisons (readability, memory, performance, portability).
  12. **Edge-case awareness:** Boundary inputs, overflow, allocation/error checks handled incrementally.
  13. **Independent implementation:** Graded exercises (prediction, fill-in, construction, tracing, debugging, transfer) with hints before solutions.
  14. **Cross-document consistency:** Main note, experimental lab, and cheat sheet agree on standards, terminology, examples, and outputs.
  15. **Operation coverage & semantic isolation:** Essential construct operations (`declaration`, `initialization`, `access`, `modification`, `invocation`, `iteration`, `cleanup`) taught with syntax/preconditions/restrictions under target-language semantics (zero cross-language confusion or untaught constructs in exercises).
- **Mathematics:** Mandatory Question-Family Discovery + Method-Selection Matrix (computational) or quantifier/hypothesis-tracked proofs + counterexamples (proof-based), step-by-step aligned derivations, valid shortcuts with failure bounds, and independent answer-verification checks with failure boundaries.
- **Physics:** Phenomenon-first intuition, explicit system boundary/reference frame/sign conventions, governing laws vs. constitutive/idealized relations, SI units, symmetry/method selection, derivations, unit-checked numericals, and limiting-case checks.
- **Electrical & ECE:** Passive sign convention & terminal polarities, topology/analysis-method selection, operating-regime checks (virtual short vs. saturation/clipping, cutoff/triode), waveform/frequency links, non-ideal limits, and fault diagnosis.
- **AI / ML & Deep Learning:** Geometric/scalar intuition before formalism, model/objective/solver separation, verified multi-round numerical or tensor-shape traces + unseen inference, verified Python code (or honest static label), and leak-free evaluation/stability diagnosis.
- **Cybersecurity:** Asset/trust-boundary/threat model, sanitized vulnerable-vs.-fixed defensive demos, permitted benign + neutralized denied verification, residual gaps, and strict safety compliance.
- **Chemistry & Biology:** Scale selection or macroscopic–molecular–symbolic triplet, proximate-vs.-ultimate or thermodynamics-vs.-kinetics separation, structure–function/electron flow, perturbation prediction, and physical/bio-lab safety.
- **Non-STEM & Humanities:** Authentic chronology/primary-source/historiographical/causal/textual/economic/IRAC/spatial reasoning with competing interpretations, cited evidence locators, and strict Non-STEM Isolation (zero forced STEM, coding, or ML boilerplate).
