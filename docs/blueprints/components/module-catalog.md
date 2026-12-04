# Conditional teaching moves

Load this page when a selected master needs a teaching move beyond its own instructions. These are choices for an author, not software components or checks to execute.

| Need in the request | Use when | What to add and review |
|---|---|---|
| Syntax & operational semantics | The learner must read, write, trace, or debug an unfamiliar language construct, command, or API | Follow the **Syntax** micro-skeleton ([concept-reasoning.md](../../procedures/authoring/concept-reasoning.md)): purpose $\to$ general syntax (required vs. optional placeholders) $\to$ token explanation $\to$ minimal single-operation examples $\to$ variations $\to$ behavior $\to$ 5-part inline errors $\to$ targeted practice. |
| Question and method selection | The learner must select between 2+ plausible methods, formulas, or algorithms on unfamiliar problems | Apply **Method-Selection Intelligence** ([concept-reasoning.md](../../procedures/authoring/concept-reasoning.md)): recognition matrix / decision tree, conditional selection & flip rules, deceptive look-alike contrasts, and at least one unlabeled transfer case. |
| Proof construction | The learner needs to establish or refute a claim | Follow the **Proof** micro-skeleton: identify quantifiers and hypotheses, choose strategy, justify key steps (marking hypothesis use), test a dropped-hypothesis counterexample, and assign proof construction or repair. |
| Spatial or graph interpretation | Position, scale, shape or direction changes the explanation | Guide the learner's attention to the relevant feature, interpret it, and ask for a prediction from a changed position or variable. |
| Practical procedure or experiment | The learner must perform, reproduce, or assess a process | Follow the **Procedure** or **Experiment** micro-skeleton: setup and conditions, justified consequential steps, observations vs. predictions and uncertainty, then a diagnostic error check. |
| Code, trace and diagnosis | The learner must program or understand execution | Connect small single-operation fragments and complete programs to a state/memory trace and expected output; follow the **Diagnostic Task** micro-skeleton for symptom $\to$ evidence $\to$ root cause $\to$ fix $\to$ retest. |
| Chronology and causal explanation | The learner must connect events, causes and consequences | Anchor the sequence in time, trace an actor or institution through change, and give a source-based explanation task. |
| Evidence and argument | The learner must interpret evidence, critique a claim or weigh an objection | Model a claim, evidence and warrant, then provide a new excerpt, case or objection with criteria for a defensible response. |
| Rule and usage | The learner must recognize or produce language in context | Compare minimally different examples, repair a plausible error, and request a new sentence in a specified context. |
| Real-world map & naming fix | Concept has real uses or misleading name | Open with tiny concrete example table, applications table, and name clarification. |
| Motivation & baseline limitations | Learner asks "why not use X?" | Show concrete numbers where simpler baseline is limited + contrast visual (qualified, not exaggerated). |
| Progressive symbols & local foundation | Formulas rely on unfamiliar math/tools | Introduce symbols as needed (with clash note), teach prerequisite tools locally, and place full Symbol Dictionary at the end. |
| Component-to-matrix construction | A component view clarifies a central vectorization | Bridge from a representative component to indexed sums and compact matrix form. For matrix-native objects, justify the operator and its shapes directly. |
| Spacious math & formula walkthroughs | A substantive mathematical argument serves the objective | Follow [math_gates.md](../../../core/math_gates.md) (bridge before formula, `aligned`/`cases`, visible milestones and descriptive folds below principal results, compact-reference & non-recursive exceptions). |
| Multi-iteration hand trace | Concept involves iterative updates/steps | Trace consecutive meaningful states on one tiny shared worked example, explaining the progress criterion, whether progress is guaranteed, and failure/stopping conditions. |
| Limits, myths & "NOT required" | Readers confuse adjacent assumptions | Contrast with counterexamples, state what is **NOT** assumed/required, and give `Mistake \| Fix` table. |
| Visual reasoning | Spatial, curve, or flow structure matters | Place at inflection points via [visual guidance](../../procedures/authoring/representations.md). |
| Retrieval & practice cues | Practice supports the objective and the source policy permits it | Keep brief retrieval cues in the main note. Put fuller practice in a mastery companion when the resolved plan includes one. |

Select only moves needed by the current objective. Review the actual note with [the manual checklist](../../procedures/review/verification-checklist.md).
