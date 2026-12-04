# Subject Theory Profiles & Misconception Catalog

## Activation & Purpose

Load **only** when the topic uses `general` / lacks a dedicated `docs/blueprints/subjects/*.md` blueprint, requires cross-disciplinary equivalence/secondary checklists absent from loaded `subjects/<p>.md`, or builds `M6` misconception distractors ([assessment.md](../formats/assessment.md)). **Skip** when active `subjects/*.md` already cover the discipline (e.g., ML, Biology, Chemistry) or on compact `M3` routes. Load only the matching discipline and topic family.

## 1. Teaching profiles for disciplines without a dedicated blueprint

Select **only** the matching discipline row(s) and adapt them via the Dynamic Educational Skeleton ([adaptive-engine.md](../../procedures/authoring/adaptive-engine.md) §1A).

**Strict Non-STEM Isolation Guard:** Non-STEM humanities, social science, law, business, and language notes must **never** inherit irrelevant STEM derivations, programming exercises, ML terminology (`dataset`, `hyperparameter`, `loss function`, `training/inference`), algorithmic pseudocode, or software-lab scaffolding unless the specific topic genuinely requires quantitative/computational analysis (e.g., econometrics or digital humanities).

**Unregistered-Subject Dynamic Fallback Protocol:** For any discipline not listed in [subject-registry.yaml](../../dispatch/subject-registry.yaml) or the table below, do **not** require a dedicated static template. Classify the topic across the 3-axis classifier (`domain`, `subdomain`, and the 10 granular `knowledge_types` in [adaptive-engine.md](../../procedures/authoring/adaptive-engine.md) §0) and dynamically assemble the matching micro-skeletons ([concept-reasoning.md](../../procedures/authoring/concept-reasoning.md)) and domain subtemplate(s) around the learner's actual required capabilities.

| Topic family | Preferred pedagogy, evidence & representations | Independent mastery task & quality check |
|---|---|---|
| History | Periodization and chronology; actors, institutions, and structural vs. contingent causation; primary vs. secondary source provenance and bias; competing historiographical interpretations; dated timelines and sourced historical maps | Support a causal claim with dated primary evidence, evaluate what a source omits or biases, and weigh two competing historical interpretations |
| Geography, environmental science | Spatial distribution, scale dependence (local to global), physical/human feedback processes, map keys/projections/boundaries, and data uncertainty | Interpret a mapped spatial pattern or changed environmental process using identifiable scale, boundary, and evidence features |
| Astronomy | Connect observation to geometry, scale, and physical model. Use a verified view or orbit diagram when the geometry matters. | Infer a physical relationship from an observation and identify the assumptions. |
| Mechanical, civil, aerospace and chemical engineering | Model the system or control volume using a faithful diagram. Specify load, flow, sign convention, units, boundary conditions and regime where applicable. | Select a model or equation, calculate or reason through a design trade-off and check physical plausibility. |
| Materials science | Connect composition and processing to structure, properties and performance. Use a labeled micrograph, phase diagram or curve where needed. | Trace a property change through a structural change and identify a limit on that explanation. |
| Medicine and health sciences | Connect normal structure and function to mechanism, evidence and clinical context. Verify consequential claims and keep cases educational. | Explain a hypothetical observation or interpret evidence at the learner's level. |
| Economics | Choice under scarcity, incentives, constraints, equilibrium, comparative statics (movement along vs. shift of curves), *ceteris paribus* assumptions, and empirical limits of idealized models | Predict directional equilibrium changes under a shock, name fixed assumptions, and explain where real-world frictions break the ideal model |
| Finance | Put dated cash flows on a timeline. Connect compounding and discounting to rate and period conventions and assumptions. | Choose a consistent rate and time basis, compare values at a common date, and explain what the result means. |
| Accounting | Identify a transaction, classify accounts and model entries, ledger effects and statement effects as relevant. | Post a new transaction, justify the entries and check the resulting balances. |
| Business and management | Bounded organizational case analysis, stakeholder incentives and resource constraints, explicit decision frameworks (e.g., unit economics, Porter/SWOT/options trade-offs with criteria), and sensitivity to changed assumptions | Recommend and defend a strategic choice with explicit criteria and evidence, then analyze how a changed assumption flips the decision |
| Political science and law | Institutional authority and jurisdiction; legal/constitutional rule $\to$ elements $\to$ exceptions $\to$ fact-based case application (IRAC); precedent, competing interpretations, and verified current-law scope | Apply a rule or precedent to changed facts, separating rule statement, fact-by-fact analysis, counterarguments, and defensible conclusion |
| Psychology and sociology | Operationalized constructs, study design (experimental, longitudinal, observational), competing theoretical frameworks, sampling/cultural generalizability, confounds, and correlation vs. causation | Interpret an empirical finding, identify design threats/confounds, and specify which causal claims the design does and does not support |
| Philosophy | Frame the philosophical question, charitably reconstruct formal/informal arguments (premises $\to$ conclusion), separate validity from soundness, expose hidden assumptions, and test strongest objections and counterexamples | Evaluate an argument's validity and soundness, supply a counterexample, or defend a reply against the strongest objection |
| Literature | Close reading of specific passages, literary form/genre/rhetorical devices, and historical/cultural context (providing plot summary only as needed for analysis), building a passage-grounded interpretive thesis | Defend an interpretive reading of an unseen passage using close textual evidence and evaluate a plausible alternative reading |
| Languages and grammar | Communicative context, form–meaning–use mapping, minimal-pair contrasts, register/pragmatics, error correction, and usage rules | Diagnose and repair a plausible usage error and produce an original sentence fitting a specified register and context |

### Cross-discipline examples

Apply equivalent rigor to each discipline's central mechanisms (pedagogical counterparts, not claims of mathematical equivalence):

| ML Pedagogical Move | Algorithms Equivalent | Physics Equivalent | Biology Equivalent |
|---|---|---|---|
| Dataset walkthrough | Concrete input trace | Physical system setup | Biological system / organism context |
| Model architecture | Data representation & invariants | Physical model & idealizations | Structural organization |
| Loss function explanation | Problem objective & correctness | Governing physical relationship | Functional / fitness outcome |
| Gradient update trace | State transition trace | Change in physical quantities | Molecular or cellular transition |
| Convergence analysis | Termination & correctness proof | Equilibrium / steady-state analysis | Regulation / homeostasis dynamics |
| Hyperparameter sensitivity | Algorithm configuration | Parameter / boundary dependence | Environmental / regulatory influence |
| Generalization | Validity across input classes | Model validity regime | Generalizability across contexts |
| Regularization trade-offs | Time/space resource trade-offs | Approximation trade-offs | Physiological / evolutionary trade-offs |
| Model failure analysis | Invalid preconditions / edge cases | Breakdown of idealization | Disruption of biological function |

## 2. Selectable Topic-Family Theory Completeness Catalogue

Use the matching topic family as a **selectable checklist** during [curriculum discovery](../../procedures/authoring/curriculum-discovery.md)—include only what fits the note's scope, but do not silently omit core pillars of the requested topic:

### Computer Science
- **Programming fundamentals:** Types, evaluation order, control flow, scope, binding, state.
- **Memory management:** Allocation, lifetime, aliases, ownership, invalid access.
- **Object-oriented programming:** State, behavior, abstraction, dispatch, composition vs. inheritance.
- **Functional programming:** Pure functions, composition, immutability, closures, evaluation strategy.
- **Data structures:** Representation, operations, invariants, complexity & memory trade-offs.
- **Algorithms:** Correctness, termination, complexity, invariants, alternative approaches.
- **Operating systems:** Abstractions, isolation, address translation, resource management, concurrency.
- **Computer architecture:** Instruction semantics, datapaths, control, pipelining, memory hierarchy.
- **Databases:** Data models, integrity constraints, query semantics, transactions/ACID, storage/indexing.
- **Networking:** Protocol semantics, encapsulation, state machines, latency/bandwidth, partial failure.
- **Compilers:** Lexing, parsing, semantic analysis, IR, optimization, code generation.
- **Distributed systems:** Coordination, partial failure, time/ordering, consistency, replication.
- **Cybersecurity:** Threat models, trust boundaries, security properties, defensive mechanisms.
- **Software engineering:** Requirements, abstraction boundaries, coupling/cohesion, testing, maintenance.
- **Computer graphics:** Coordinate systems, transformations, projection, rasterization/rendering.

### Mathematics
- **Arithmetic & Algebra:** Number representations, operations, equivalence transformations, solution conditions.
- **Calculus:** Limits, continuity, rates of change, accumulation, approximation & error.
- **Linear algebra:** Vector spaces, linear transformations, basis, rank, eigenvalues/invariance.
- **Probability & Statistics:** Sample spaces, events, distributions, dependence, sampling, estimation, uncertainty, inference.
- **Discrete mathematics:** Logic, quantifiers, proof techniques, induction, discrete structures.
- **Differential equations:** Governing relationships, initial/boundary conditions, qualitative & analytical solution behavior.
- **Real & Complex analysis:** Rigorous definitions, convergence, counterexamples, analyticity, contour reasoning.
- **Abstract algebra:** Algebraic structures, axioms, operations, structure-preserving maps.
- **Numerical analysis & Optimization:** Approximation, conditioning, stability, error bounds, objectives, feasible regions, optimality conditions, convergence.

### Natural Sciences
- **Mechanics:** Reference frames, forces, motion, energy, momentum, conservation laws.
- **Thermodynamics:** Systems, state variables, processes, energy conservation, entropy, irreversibility.
- **Electromagnetism:** Charges, fields, potentials, interactions, governing laws.
- **Waves & Optics:** Oscillation, superposition, propagation, interference, diffraction.
- **Quantum mechanics:** States, observables, measurement, probabilistic predictions, uncertainty.
- **Chemistry & Biology:** Canonical checklists & misconceptions live in [chemistry.md](../subjects/chemistry.md) and [biology.md](../subjects/biology.md).

### Engineering
- **Circuit theory & Electronics:** Voltage, current, circuit laws, power, equivalent circuits, semiconductor behavior, switching, amplification.
- **Signals, Control & Communications:** Signal representations, transforms, system properties, feedback, stability, response, modulation, channels, noise, information transfer.
- **Materials, Solid & Fluid Mechanics, Heat Transfer:** Structure-property-failure links, loads/stress/strain/constitutive models, flow/pressure/conservation/regimes, conduction/convection/radiation/thermal resistance.
- **Robotics:** Kinematics, dynamics, sensing, estimation, control, uncertainty.

### Humanities & Social Sciences
- **Microeconomics & Macroeconomics:** Choice, incentives, constraints, market structure, equilibrium, aggregate quantities, institutions, dynamics, policy.
- **Psychology & Sociology:** Constructs, mechanisms, measurements, evidence, social structures, institutions, theoretical perspectives.
- **Political science:** Power, institutions, governance, political behavior.
- **History:** Chronology, primary vs. secondary sources, context, causation, competing interpretations.
- **Philosophy:** Problems, concepts, arguments, validity vs. soundness, objections, alternatives.
- **Literature, Linguistics & Geography:** Language/structure/context/interpretation; phonology/morphology/syntax/semantics/pragmatics; spatial relationships, scale, human-environment interaction.

## 3. Discipline-Specific Misconception Library

Place relevant clarifications inline beside the concept where confusion arises using the canonical 5-step internal misconception diagnosis and placement workflow in [pedagogical-intelligence.md](../../procedures/authoring/pedagogical-intelligence.md).

### Computer Science
- **Pointer vs. pointed-to value:** Memory address vs. dereferenced object.
- **Concurrency vs. parallelism:** Overlapping logical progress vs. simultaneous physical execution.
- **Process vs. thread:** Isolated resource ownership vs. shared-address execution context.
- **Stack vs. heap:** Language storage-duration/lifetime semantics vs. implementation-dependent memory placement (noting compilers may optimize or escape-allocate objects).
- **Time complexity vs. wall-clock runtime:** Asymptotic growth rate vs. constant factors and hardware effects.
- **Authentication vs. authorization:** Verifying identity vs. granting permissions.
- **TLB miss vs. page fault:** A TLB miss means only that the translation is not cached in the TLB—the subsequent page-table lookup may resolve to a valid resident page with no fault; a page fault occurs when lookup fails (non-resident/unmapped page, **permission violation**, or architecture-specific fault).
- **Bandwidth vs. latency:** Transfer capacity per unit time vs. end-to-end delay.
- **Database isolation vs. atomicity:** Visibility of concurrent transactions vs. all-or-nothing commit/rollback.

### Mathematics & Statistics
- **Function vs. equation:** Input-to-output mapping vs. equality statement (which may express a definition, identity, relationship, or constraint to solve).
- **Continuity vs. differentiability:** Unbroken behavior vs. well-defined local linear slope.
- **Necessary vs. sufficient:** Direction of logical implication: if $A \Rightarrow B$, then $A$ is **sufficient** for $B$, and $B$ is **necessary** for $A$.
- **Local vs. global optimum:** Best within a neighborhood vs. best across the entire feasible domain.
- **Independent vs. mutually exclusive:** $P(A \cap B) = P(A)P(B)$ vs. disjoint events ($P(A \cap B) = 0$).
- **Correlation vs. causation:** Statistical association vs. causal interventional effect.
- **Probability density vs. probability:** Density value $f(x)$ (can exceed 1) vs. integrated area over an interval.
- **$p$-value vs. $P(H_0 \mid \text{data})$:** Probability, assuming $H_0$ is true, of observing a **test statistic** at least as extreme as the observed value under the null distribution—not the probability that $H_0$ is true.
- **Numerical evidence vs. proof:** Examples check plausibility; they do not establish universal truth.

### Natural Sciences
- **Heat vs. temperature:** Energy transfer driven by temperature difference vs. thermodynamic state variable.
- **Mass vs. weight:** Inertial/gravitational matter property vs. gravitational force.
- **Velocity vs. acceleration:** Rate of position change (with direction) vs. rate of velocity change.
- **Energy vs. power:** Total work/energy quantity vs. rate of energy transfer per unit time.
- **Chemistry & Biology:** Owned by [chemistry.md](../subjects/chemistry.md) and [biology.md](../subjects/biology.md).

### Humanities & Social Sciences
- **Demand vs. quantity demanded:** Entire price-quantity relationship (curve) vs. quantity at one price.
- **Nominal vs. real value:** Current monetary units vs. inflation-adjusted purchasing power.
- **Economic growth vs. development:** Output expansion (GDP) vs. broader structural and welfare outcomes.
- **Chronology vs. causality:** Temporal precedence (*post hoc*) vs. demonstrated causal mechanism.
- **Primary vs. secondary evidence:** Contemporary/direct artifact of the subject vs. later scholarly analysis.
- **Valid vs. sound argument:** Logically valid form vs. valid form with true premises.
- **Descriptive vs. normative claim:** What *is* observed vs. what *ought* to be valued or done.
