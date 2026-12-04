# Adversarial Theory Review & Unified Depth Verification

## Purpose & Independent Role Separation

Separate **Generator (authoring), Independent Auditor (criticism & scoring), and Repairer (targeted fixing)** so review is genuinely diagnostic rather than rubber-stamping an author's own draft:
- **Independent Reviewer Context:** Whenever the host environment supports spawning a separate read-only subagent or reviewer context, evaluate the candidate note against [theory-rubric.md](theory-rubric.md) and the subject blueprints in an independent context (passing the draft and source bounds without author self-attestation).
- **Separated Self-Review Fallback:** When no separate reviewer context is available, execute strictly isolated drafting, auditing, and repair passes, and disclose honestly in `quality_manifest` (`review.theory: manually_reviewed` rather than `independently_reviewed`).
- **Anti-Inflation & Non-Fabrication Rule:** Never accept author self-declaration as proof, never fabricate verification or scores, never suppress failed criteria or Critical omissions, and never mark below-target (`< 90/100` or failing essential floors) notes as unconditionally `accepted`. Inspect actual paragraphs, equations, code, examples, and claims against [educational-editor.md](educational-editor.md) and [adaptive-engine.md](../authoring/adaptive-engine.md).

## 1. Seven Consolidated Review Perspectives

Apply these seven diagnostic perspectives in a single consolidated manual review pass (no separate redundant full-document review passes or subagents required):

| Perspective | What It Hunts For |
|---|---|
| **1. Sequential beginner review** | Read strictly from start to finish with every collapsed (`-`) fold still closed as a first-time learner; find the **earliest** unexplained symbol (including inside equations or closed answer folds), sign convention used in a worked calculation before its defining section, open (`+`) example/checkpoint relying on a symbol or form defined only inside a collapsed `-` fold, analogy-to-formalism cliff, missing essential prerequisite, or unsupported formula—repairing the earliest defect before reviewing dependent sections |
| **2. Professor perspective** | Missing curriculum pillars, superficial mechanism descriptions lacking causal *why*, misleading analogies/simplifications, omitted variants/limitations, compressed later sections |
| **3. Mathematical perspective** | Generalized-first abstraction inversion, skipped foundational derivations, dropped numerical-stability identities or precision/overflow/underflow caveats, missing regularity/boundary qualifications, tie-handling or monotonicity errors, missing final-iteration objective values, invalid algebra, missing parameter bounds/equality/tie-policy conditions, set-vs.-index notation drift, empirical-to-monotonic overclaims, hidden fold-only milestones |
| **4. Visual-learning perspective** | Prohibited standalone SVG (`.svg`/`.svgz`, inline/URI/remote/SVG-to-PNG) or locally generated plots/PNGs/AI art/ASCII; missing Visual Learning Contract or abstraction-level mismatch (e.g., advanced multi-regime grids in beginner intros); high Explanatory-Burden figures or prestige-source selection over intuition-first clarity; non-comparable before/after visuals; inadequate per-section visual coverage; Wikimedia/Wikipedia-only tunnel vision; unverified raster binary signatures, watermarked stock previews, stripped watermarks, missing source attribution, or unverified image-inspection claims; verbose `>6` word or HTML-tagged Mermaid node labels, overly wide LR layouts, missing loop/stopping conditions, or Mermaid diagrams repeating prose without structural intuition; generic web figures misrepresented as custom example data; 3-way redundant intro/caption/interpretation prose; or broken local paths |
| **5. Textbook-editor & collapsed-state perspective** | Compressed research-paper shorthand, dense multi-paragraph openings, substantive pillars compressed into bullets, overloaded single-paragraph limitations, oversized individual `aligned` rows or horizontally packed composite formulas, inconsistent numerical precision (`=` vs. `\approx`), missing final iteration summaries, unseen inference buried in prose, hidden learning-objective proofs, text-heavy mental models, repetitive `"Notice..."`/`"Crucially..."` phrasing, and broken reading rhythm |
| **6. Practical-learning & independent-learning perspective** | Theory disconnected from implementation, conflated cost components (data reference vs. read/copy vs. index vs. query), omitted edge cases, weak fading/transfer readiness to solve unfamiliar cases (evaluating preparation without claiming empirical mastery) |
| **7. Source-review perspective** | Unsupported certainty, conflated epistemic statuses, library/version/variant conflation, missing primary references, inaccurate attribution, or source-policy breaches |

### Mandatory Diagnostic Questions

1. What could a careful learner **incorrectly conclude** after reading this explanation?
2. Which central mechanism has been **described** (terminology/operation) without being **explained** (cause/why)?
3. Which high-priority concept from the [shared concept plan](../authoring/curriculum-discovery.md) fails its required depth or completion condition?
4. Which mathematical transition, claim qualification, or ideal-to-real assumption shift is unjustified?
5. Where does the running example stop supporting the explanation or fail to interpret *why* its result matters?
6. Could the learner apply this theory to an unfamiliar case or reason in reverse from an observed failure?

### Explanatory Failure Modes & Conceptual Why-Depth (Internal Diagnostic Only)

Search drafts for these explanatory failure modes without emitting a visible checklist:

| Failure Mode | What It Looks Like |
|---|---|
| **Circular explanation** | Explains a term using the term itself |
| **Mechanism omission** | States what happens without explaining the causal transition |
| **Algebraic teleportation** | Skips the exact transformation the learner needs to follow |
| **Analogy substitution** | Leaves an analogy standing in place of the actual mechanism |
| **Representation mismatch** | Diagram, equation, and prose describe inconsistent systems |
| **Example illusion** | One lucky example hides an invalid generalization |
| **Assumption invisibility** | Presents a conditional theorem/rule as universally true |
| **Definition overload** | Introduces too many mutually dependent terms at once |
| **False completeness** | Name-drops advanced jargon without teaching its mechanism |
| **Procedure memorization** | Gives steps without why they hold (`Level 1–2` instead of justification) |
| **Context-free formalism** | Drops equations without establishing what question they answer |
| **Unsupported certainty** | States plausible hypotheses or conditional results as settled fact |
| **Premature mathematical tool use** | Applies Taylor expansion, Newton's method, etc. before teaching the tool on a simple 1D case |
| **Empirical-to-monotonic / cost conflation** | Turns a tendency into a monotonic guarantee or equates dataset reference retention with full scan/copy cost |
| **Single-step iterative trace** | Stops an iterative algorithm after one round without state carryover or unseen inference |

*(Check Perspectives 1–7 above concurrently for jargon cliffs, generalized-first inversion, operator dumping, prohibited/unverified/single-token visuals, hidden fold-only reasoning, variant conflation, and compressed tone.)*

**Conceptual "Why-Depth" Check:** Within the existing unified `0–5` scale, ensure core mechanisms rise past bare **operation** (*"subtracts $\eta\nabla J$"*) through **immediate reason** (*"steepest local descent direction"*), **mathematical/causal justification** (*first-order expansion $J(w+\Delta w) \approx J(w) + \nabla J(w)^\top \Delta w$*), and **validity boundary** (*holds locally for small steps at nonstationary points, not arbitrary step sizes or global optimality*).

### Mathematical Derivation Defects (Internal Review Criteria)

Read the draft twice, first with formula folds closed to check the visible argument, then with them open to inspect each consequential step. A missing core derivation in comprehensive theory is a `Major` defect even when the formula is correct. If the source policy forbids filling the gap, identify the missing source material and repair the visibility or attribution within the authorized scope.

| Mathematical Defect | Required Repair |
|---|---|
| **Fold-only reasoning** | Restore assumptions, milestones and conclusions to the visible argument |
| **Fragmented reasoning** | Group connected equations under one objective and give their operations explanatory transitions |
| **Definition treated as theorem** | Identify the stipulation and motivate its meaning |
| **Missing derivation** | Construct the formula completely from established principles/identities |
| **Missing algebraic transitions** | Restore the missing transformations in the visible derivation or its existing solution/formula fold, as appropriate |
| **Unexplained cancellation** | Explain explicitly which factors cancel and why |
| **Missing assumption** | State conditions/hypotheses required for the transformation to hold |
| **Circular proof** | Replace with valid independent starting principles |
| **Sign inconsistency** | Correct the derivation and propagate across examples/labs/cheatsheets |
| **Incorrect normalization** | Align sum, mean, and regularization penalty scaling explicitly |
| **Unexplained mathematical identity** | Establish the identity cleanly before invoking it downstream |
| **Undefined symbol** | Define the symbol locally before first use |
| **Invalid dimension** | Clarify array shapes, component correspondence, and transposes |
| **False mathematical necessity** | Distinguish a modeling choice/link convention from a unique theorem |
| **Approximation presented as equality** | Restore `≈` and state the error/approximation regime |
| **Numerical example presented as proof** | Supply the general derivation alongside illustrative checks |
| **Unexplained final expression** | Interpret what each term, sign, and boundary in the result means |

A compressed topic list leaves a mechanism-level objective incomplete. Treat missing core conceptual or causal reasoning as a substantive defect even when the equations are correct. Locate the missing transition, causal explanation or worked contrast and repair the gap locally. Use prediction, diagnosis or transfer checks for objectives beyond recall.

## 2. Mandatory Beginner Simulation Audit (CS & Technical Topics)

Assign an independent auditor (or an isolated review pass, clearly disclosed) the persona of a learner holding **only the explicitly declared prerequisites**:
1. **First-occurrence scan:** Read strictly sequentially from start to finish with `-` folds closed and log the first occurrence of every unexplained construct, keyword, operator, command, parameter, API, notation, or technical term.
2. **10-Task Simulated Mastery Test:** Attempt directly from the visible note (without external lookup or copying a full solution) to: (1) write essential syntax from memory, (2) explain every important component, (3) construct a minimal example independently, (4) predict its output, (5) trace its execution, (6) recognize an intentionally incorrect example, (7) explain why the error occurs, (8) correct the error, (9) solve a new problem of the same category, and (10) select an appropriate approach for a different problem.
3. **Disclosure & failure rule:** Always label this explicitly as a **simulated learner evaluation** (never verified human student data). If these capabilities cannot reasonably be developed from the notes alone, fail acceptance regardless of surface polish.

## 3. Structured Defect Contract, Severity & Bounded Refinement Loop

Record every auditor finding with actionable precision so the Repairer can fix the earliest upstream root cause and the Re-auditor can verify closure:

```yaml
defect_finding:
  rule_id: "<F01..F23 | V01..V14 | E01..E28 | RUB-001 | subject-rule>"
  location: "<Note Title#Heading (line N)>"
  defect: "<exact technical, pedagogical, visual, or structural failure>"
  educational_consequence: "<how this harms beginner comprehension, accuracy, or transfer>"
  severity: "<critical | major | moderate | minor>"
  evidence: "<exact quoted passage or observed output>"
  concrete_correction: "<targeted upstream + downstream repair>"
  acceptance_evidence: "<observable check proving the repair resolved the defect>"
```

**Bounded Refinement Loop (`Generate → Audit → Evaluate → Repair → Re-audit`):**
1. **Audit & Score:** Evaluate against the harmonized **`>= 90/100`** threshold, essential-dimension floors (`>= 4.0/5`, `Accuracy >= 4.75/5`), and applicable Conditional Subject-Specific Quality Gates in [theory-rubric.md](theory-rubric.md).
2. **Repair:** When `< 90/100`, any essential floor fails, or any Critical/Major defect exists, apply targeted dependency-aware repairs (`theory`, visuals, examples, and companions) rather than regenerating unaffected sections.
3. **Re-audit & Convergence Guard:** Re-audit all repaired and dependent spans. Stop immediately once verified `>= 90/100` with `0` Critical defects, OR stop after **at most 2–3 targeted passes** if a missing source/host capability or convergence plateau prevents further genuine improvement—honestly finalizing as `accepted_with_disclosed_limitations` (non-Critical gaps only) or `blocked` (if Critical/below-floor). Never repeat ineffective edits endlessly or inflate scores to exit.

| Severity | Examples | Required Action |
|---|---|---|
| **Critical** | Fabricated source/observation, unsafe lab/security instruction, fundamentally wrong theorem/formula, untaught constructs in CS exercises, omitted core question family/proof, Non-STEM template leakage, prohibited SVG/local plot | **Block acceptance** until fixed and re-audited |
| **Major** | Incorrect derivation/sign/operator, missing central mechanism, missing essential prerequisites or core mathematical tool bridges, silent omission of major `M1` curriculum pillars, silent omission of required permitted visuals, broken implementation contract | **Repair and re-audit** affected sections & bundle |
| **Moderate** | Unexplained prerequisite, weak/non-discriminating example, missing qualification | **Improve** the affected explanation locally |
| **Minor** | Awkward phrasing, spacing, redundant sentence | **Editorial polish** (never override deeper checks) |

- **Dependency-aware repair:** If an equation, sign, or assumption is corrected in `theory`, trace and update every dependent worked example, visual correspondence, and included `artifact_plan` companion (`experimental_lab`, `mastery_pack`, or related notes).
- **Honest verification limits:** Record this as manual semantic review of the note's content (disclosing `independently_reviewed` vs. `manually_reviewed`); actual learner mastery is measured only through assessment responses, never self-assessed completeness.
