# Concept Reasoning Intelligence

## Purpose

Select the **explanatory strategy** per concept inside the [shared internal concept record](adaptive-engine.md) rather than forcing every section of a note through one fixed sequence. Different concepts inside the same subject require distinct reasoning structures and completion criteria.

## Thirteen Concept Reasoning Types & Completion Criteria

Assign one primary reasoning type (or sequence across sub-concepts) inside the internal concept record:

| Reasoning Type | Explanatory Sequence | Completion Requirement |
|---|---|---|
| **Definition** | Need $\to$ precise meaning $\to$ ordinary translation $\to$ example & non-example | When a genuine confusing distinction exists, separate it from its closest misleading alternative |
| **Mechanism** | Initial state $\to$ operation $\to$ causal intermediate changes $\to$ outcome | Justify consequential state transitions |
| **Transformation** | Input representation $\to$ operation $\to$ preserved vs. changed properties | Distinguish explicitly what information is preserved, changed, or lost |
| **Mathematical relationship** | Motivation $\to$ quantities $\to$ structural construction $\to$ interpretation & limits | Explain *why* the mathematical structure captures the relationship |
| **Theorem** | Exact hypotheses $\to$ assertion $\to$ proof/justification $\to$ consequences | Establish hypotheses, logical validity, and scope |
| **Algorithm** | Problem & representation $\to$ **appropriate correctness principle** ([algorithms.md](../../blueprints/subjects/algorithms.md)) $\to$ operations $\to$ complexity | Verify correctness and progress, termination, or liveness as appropriate under preconditions |
| **Statistical inference** | Observations $\to$ probabilistic model $\to$ estimand/statistic $\to$ uncertainty | Separate estimand, estimator, assumptions, and uncertainty |
| **Architecture** | Purpose $\to$ components & contracts $\to$ interactions $\to$ isolation/failure boundaries | Trace interactions and responsibilities across boundaries |
| **Scientific process** | Entities & conditions $\to$ interactions $\to$ governing laws $\to$ evidence | Distinguish theoretical mechanism from observational evidence |
| **Historical explanation** | Prior context $\to$ chronology $\to$ causal mechanisms $\to$ evidence | Evaluate competing causal interpretations when materially contested |
| **Design decision** | Requirements $\to$ candidate alternatives $\to$ constraints & trade-offs $\to$ choice | Compare trade-offs under stated constraints without inventing a single artificial winner |
| **Diagnostic reasoning** | Symptom $\to$ competing causes $\to$ discriminating check $\to$ **proposed / analytically justified remediation** | Distinguish confirmed causes from plausible hypotheses |
| **Procedure** | Preconditions $\to$ ordered actions with reasons $\to$ expected outcome $\to$ check | Establish how successful completion can be verified |

For a multistage process, trace inputs, operations, retained or changing state, and outputs before describing variants. Explain the governing choice between stages and where the process can fail. For a trade-off, hold the example data constant when practical so the changed choice is visible. For a statistical tendency, use a counterexample or boundary case to show what the explanation can predict.

## Nine Domain-Specific Teaching Micro-Skeletons & Conditional Completion Criteria

Select the matching **micro-skeleton** per concept inside `educational_skeleton` ([adaptive-engine.md](adaptive-engine.md) §1A) so different sections within one document follow fundamentally different instructional progressions. **Natural-prose anti-boilerplate rule:** micro-skeletons guide explanatory flow internally—**never** expose stage labels (*"Element Explanation"*, *"Valid Usage"*, *"Micro-Skeleton"*) as repetitive headings or mechanical templates to the learner:

| Micro-Skeleton | Ordered Instructional Sequence | Conditional Completion Criterion |
|---|---|---|
| **Syntax** | Purpose $\to$ general syntax (required vs. optional placeholders) $\to$ element-by-element explanation $\to$ valid usage & variations $\to$ runtime/semantic behavior $\to$ common mistakes & diagnostics $\to$ targeted practice | Learner can read, write, modify, and debug valid vs. invalid syntax without untaught tokens |
| **Formula** | Problem/quantity need $\to$ variable/unit meaning & validity conditions $\to$ structural motivation/derivation $\to$ behavior & limiting cases $\to$ worked application $\to$ misapplication traps & independent check | Learner knows when the formula applies, how terms behave, and how to verify results independently |
| **Procedure** | Trigger & preconditions $\to$ ordered steps with reasons $\to$ decision branches $\to$ worked walkthrough $\to$ error recovery $\to$ verification check | Learner executes steps accurately, handles branches, and verifies completion |
| **Algorithm** | Problem contract & representation $\to$ intuition & baseline limit $\to$ mechanism & multi-step state trace $\to$ correctness principle (invariant/induction/exchange/recurrence) $\to$ complexity & trade-offs $\to$ boundary/failure cases $\to$ independent trace/variant | Learner traces states, justifies correctness under preconditions, and analyzes complexity/limits |
| **Mechanism** | Initial state & context $\to$ causal trigger $\to$ ordered intermediate state transitions (*how* & *why*) $\to$ observable outcome $\to$ parameter sensitivity & breakdown regime | Learner explains causal transitions and predicts outcomes under changed conditions |
| **Experiment** | Aim & hypothesis $\to$ apparatus/setup & measurement principle $\to$ variables & controlled conditions $\to$ justified procedure $\to$ observation vs. prediction & uncertainty $\to$ sources of error & safety/validity limits | Learner separates observed data from theory and diagnoses experimental error |
| **Proof** | Claim, quantifiers & exact hypotheses $\to$ proof strategy & intuition $\to$ justified logical steps (marking where each hypothesis is used) $\to$ conclusion & corollaries $\to$ hypothesis-drop counterexample & invalid-proof diagnosis | Learner verifies validity and constructs or repairs analogous arguments |
| **Architecture** | System purpose & requirements $\to$ components, interfaces & contracts $\to$ end-to-end data/control flow $\to$ isolation, trust & failure boundaries $\to$ design trade-offs & failure diagnosis | Learner traces cross-boundary interactions and evaluates architectural trade-offs |
| **Diagnostic Task** | Observable symptom & context $\to$ competing candidate causes $\to$ discriminating checks/evidence $\to$ root-cause isolation $\to$ targeted fix & verification $\to$ prevention guard | Learner discriminates competing causes from evidence rather than guessing |

## Cross-Domain Method-Selection Intelligence

Whenever two or more plausible techniques, formulas, algorithms, language constructs, circuit methods, or analytical frameworks exist for a problem class, teach **how to choose the right method BEFORE demonstrating how to execute it**:

1. **Recognition Matrices & Decision Trees (Dependency Ordering Guard):** Never place a Method-Selection Table or Decision Tree *before* its participating methods, formulas, or concepts have been introduced! Either scope mid-chapter tables strictly to already-taught methods, or place the full cross-chapter **Recognition & Decision Table** (and `mermaid` decision tree) **after** the final participating method is established (right before mixed transfer practice), mapping visible problem cues and constraints $\to$ selected method $\to$ required precondition check.
2. **Conditional Selection Rules:** State explicitly **(a)** why the selected method fits the problem structure, **(b)** why competing methods fail, diverge, or become unnecessarily costly here, and **(c)** the exact changed condition that flips the decision to another method.
3. **Deceptive Look-Alike Contrasts:** Pair superficially similar problems that demand fundamentally different approaches right beside each other (e.g., $\int \frac{1}{x^2+1}\,dx$ vs. $\int \frac{x}{x^2+1}\,dx$ vs. $\int \frac{1}{x^2-1}\,dx$; `int *p[3]` vs. `int (*p)[3]`; greedy vs. dynamic programming; nodal vs. mesh circuit analysis; Biot–Savart vs. Ampère symmetry). Highlight the single structural clue that separates them.
4. **Ambiguous & Unlabeled Transfer Prompts:** Include at least one unfamiliar, **unlabeled** practice problem (never revealing the method name in the problem title or prompt) so the learner must diagnose cues and justify method choice independently before solving.

## Concept & Equation Transitions

Connect concepts and equations through the question, operation or dependency that motivates the next step. Use those questions to plan, then write natural transitions in the note.
- **Concept transitions:** Avoid presenting individually strong sections as disconnected islands (e.g., *linear score $\to$ odds $\to$ log-odds $\to$ sigmoid $\to$ sigmoid derivative $\to$ Bernoulli likelihood $\to$ BCE $\to$ gradient $\to$ convexity $\to$ optimization $\to$ regularization $\to$ threshold*). Progress explicitly across complexity levels (such as one-variable / single-sample intuition $\to$ grouped / multidimensional formulation), and never invoke an untaught concept or optimization method (for example, naming *"Newton's method in function space"* in a closing mental model) unless its prerequisite intuition was built earlier in the note.
- **Equation-level transitions:** Replace vague leaps (*"Differentiating gives"*, *"Rearranging gives"*, *"Substituting gives"*, *"After simplification"*, *"Therefore, the objective is"*, *"The final matrix equation is"*) by naming: (1) the exact differentiation variable/rule or algebraic operation, (2) the source identity being substituted, (3) which factors cancel and why, (4) why the resulting expression measures the intended target, and (5) how scalar indices pack into vector/matrix dimensions and transposes. (Match granularity to learner mastery without omitting any step a derivation critically depends on.)
