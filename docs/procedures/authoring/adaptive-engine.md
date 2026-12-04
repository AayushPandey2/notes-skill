# Instructional Planning, Scope Budgeting & Unified Depth Scale

Use §0 on every authoring route. Use later sections when substantive planning is active. The [master registry](../../dispatch/master-registry.yaml) owns format, artifact selection, knowledge-type paths, and `knowledge_type_aliases` when normalizing older terminology. The [subject registry](../../dispatch/subject-registry.yaml) maps subject profiles.

## 0. Educational approach before drafting

In the existing request plan, determine what the learner must be able to do. Infer a reasonable level, scope, and use case if the request leaves them open. When teaching a focused subset of a broad topic, align the title or an early scope statement with what the learner will actually be able to handle. Keep this brief for a lookup, a single given problem, or a strict excerpt. Complete it after format, source permissions, and the primary subject are resolved, and before ordering or drafting the lesson.

Record these decisions internally in the existing plan:

- **Context:** subject, topic, intended learner, prerequisite knowledge, and expected exam or use.
- **3-Axis Granular Topic Classification & Mixed Subtopic Support:** Classify every substantive topic independently across three axes rather than relying on a single broad subject label:
  1. **`domain`:** Primary subject from [subject-registry.yaml](../../dispatch/subject-registry.yaml) (plus selective secondary support only where genuinely needed).
  2. **`subdomain`:** Specific sub-discipline or focus (e.g., *C pointers & manual memory*, *integration techniques*, *abstract group theory*, *op-amp circuits*, *historiographical causation*).
  3. **`knowledge_types` (10 Granular Types):** Classify both the chapter and individual subtopics across **`conceptual`**, **`syntax_based`**, **`computational`**, **`procedural`**, **`proof_based`**, **`algorithmic`**, **`experimental`**, **`architectural`**, **`diagnostic`**, and **`analytical`** (supporting **mixed classifications within a single chapter** so individual subtopics select distinct teaching micro-skeletons). Select the dominant teaching strategy from the **actual skills the learner must perform**, never from the subject's broad reputation:

  | Contrasting Verification Case | Granular Classification (`Domain / Subdomain / Knowledge Types`) | Dominant Skill-Driven Teaching Strategy |
  |---|---|---|
  | **C Pointers** vs. **Operating Systems** | C Pointers: `programming` / pointers & memory / `syntax_based`, `computational`, `diagnostic`, `architectural` · OS: `operating_systems` / scheduling & VM / `conceptual`, `architectural`, `algorithmic`, `analytical` | C Pointers prioritizes syntax templates, token rules, pointer-address traces, UB/compiler diagnostics, and coding; OS prioritizes system models, invariants, scheduling/translation traces, and trade-offs. |
  | **Calculus Integration** vs. **Abstract Algebra** | Calculus: `mathematics` / integration / `procedural`, `computational`, `diagnostic` (method selection) · Abstract Algebra: `mathematics` / groups & homomorphisms / `proof_based`, `conceptual`, `analytical` | Calculus prioritizes question-family recognition matrices, worked tiers, shortcuts/checks, and mixed drills; Abstract Algebra prioritizes definitions, quantifiers, axioms, hypothesis-tracked proofs, and counterexamples. |
  | **Physics Lab Experiments** vs. **Theoretical Derivations** | Physics Exp: `physics` / experimental measurement / `experimental`, `procedural`, `analytical` · Physics Theory: `physics` / EM or mechanics derivation / `conceptual`, `proof_based`, `computational` | Experimental physics prioritizes aim, apparatus, controlled variables, uncertainty propagation, and error diagnosis; theoretical physics prioritizes physical laws, system boundaries, derivations, and limiting cases. |

- **Objective, Demand & Practical Theory Distinction:** Record observable learning objectives and primary/supporting demands. Explicitly distinguish **practical theory** (syntax rules, operational semantics, method selection, formula validity conditions, debugging reasoning) from **abstract conceptual elaboration**—prune unnecessary abstract elaboration without removing essential prerequisites, technical precision, causal reasoning, or worked steps.
- **Approach & Flexible Starting Balance Heuristics (Never Rigid Word-Count Quotas):** Treat the domain balances below strictly as **flexible starting preferences** rather than fixed word-count quotas that override learning effectiveness, adapting per section to the topic's granular classification:
  - *Procedural / Computational Mathematics* (calculus, linear algebra computation, ODEs, transforms, probability computation): starting heuristic **~70–80% practical problem-solving / 20–30% supporting theory**—lead with question-family recognition cues, essential formulas, multi-tier worked examples, alternative methods, valid shortcuts with failure boundaries, mistakes, and graded practice.
  - *Programming & Computer Science* (language constructs, data structures, algorithms, DBMS/SQL, OS, networking, computer architecture, web dev, software engineering, cybersecurity, compilers, theory of computation, DevOps): **never** enforce a fixed code-to-theory percentage across CS domains. Define practical education as **syntax mastery + operational understanding + problem recognition + implementation + execution tracing + experimentation + debugging + independent application**, evaluated by independent learner capability rather than code block count or length. Always teach **generic syntax and individual operations before complete programs** ([programming.md](../../blueprints/subjects/programming.md)) and build a topic-specific teaching plan matching the domain's real tasks.
  - *Applied / Hybrid Quantitative & Systems* (machine learning, deep learning, ECE circuits, numerical physics): starting heuristic **~50–70% worked calculations, traces, circuits/code & scenarios / 30–50% underlying physical/mathematical theory**.
  - *Conceptual / Proof-Based Mathematics & Natural Sciences* (proof math, conceptual physics/chemistry/biology): starting heuristic **~30–50% concrete examples and proofs-as-practice / 50–70% conceptual mechanisms and formal reasoning**.
  - *Non-STEM, Humanities, Social Sciences & Law* (history, economics, philosophy, law, literature, psychology, business, geography, languages): organize around domain-authentic evidence, chronology, argumentation, close reading, case analysis, or spatial reasoning without forcing mathematical derivations, programming exercises, or ML templates.
- **Mandatory Pre-Generation Coverage Plan (Internal — Never Emit as Learner Boilerplate):** Before drafting any substantive topic (especially CS topics), plan internally across all 12 dimensions: **(1) Learning objectives**, **(2) Prerequisites** (assumed vs. local unfamiliar syntax), **(3) Core concepts**, **(4) Syntax** (templates, required vs. optional tokens), **(5) Operations** (declaration, definition, initialization, assignment, access, modification, invocation, iteration, cleanup), **(6) Variations**, **(7) Worked examples**, **(8) Errors** (compile, runtime, logic, memory, boundary, UB), **(9) Misconceptions**, **(10) Visuals**, **(11) Practice**, and **(12) Advanced content** separated from the beginner core path.
- **Coverage & Content Efficiency Rule:** Essential theory (including operational syntax/behavior explanations required for independent coding), relevant worked examples and question families, representations, independent exercises, memory or reconstruction aids, and revision. Maximize learning efficiency per reading minute: **prune non-essential trivia**, decorative background, and repetitive recaps that do not directly improve conceptual understanding, problem solving, or code correctness—while **never** omitting essential prerequisites, syntax foundations, derivations needed for understanding, or intermediate reasoning steps. Respect source boundaries, and record any essential gap that permitted materials cannot support.
- **Success evidence:** a task appropriate to the objective and a way to tell whether it was done correctly. For a chapter, reserve a task that requires choosing, interpreting, applying, or reconstructing something without mirroring the worked passage. For an assessment-only artifact, use representative items and a defensible key. For a compact reference, use a quick retrieval or selection check; this can remain internal.

Use these decisions to select examples, prioritize visuals, and budget detail. Keep the record out of student-facing notes unless requested. Standalone reference, revision, assessment and source-ordered formats keep their own scope. Revisit the plan if review finds that the note cannot support the intended task.

## 1. Three-Level Internal Planning Hierarchy

Maintain **one compact internal plan** structured at three levels rather than repeating collection metadata inside every concept or creating JSON builders (never publish internal planning records):
- **Request level:** educational approach (§0), `artifact_policy`, extensible list-based resolved `artifact_plan`, `learning_objectives`, `source_permissions`, `learner_profile` ([learner-model.md](learner-model.md)). Maintain `artifact_plan` directly inside the request plan as the single artifact manifest consumed by authoring, linking, destination, and verification rules—supporting single notes, multi-chapter collections, MOCs, playlist sets, standalone labs/sheets, create-vs.-update operations, and asset permissions without fixed 3-file assumptions:

```yaml
artifact_plan:
  artifacts:
    - id: <artifact-id>
      role: <theory | experimental_lab | mastery_pack | moc | video_note | reference | implementation_guide | assessment | synthesis>
      master: <M1..M7 | video_notes>
      preset: <none | preset-id>
      action: <create | update>
      filename: <intended filename>
      required: <true | false>
      planning_status: <planned | omitted>
      dependencies: []
  omitted_artifacts: [] # role + reason + objective evidence; never a dangling navigation target
  permissions:
    external_visuals: <true | false>
```

- **Collection level** *(only when bundled or multi-chapter)*: `notation`, `canonical_definitions`, `shared_examples`, `concept_ownership` ([knowledge-consistency.md](knowledge-consistency.md)).
- **Concept level:** `concept_id`, **`learning_objective`** (required anchor for reasoning, examples, coverage, mastery, and verification), `role` (`prerequisite`, `core`, `extension`, `advanced`), `dependencies`, `knowledge_type`, `primary_subject` (+ selective secondary support), `concept_reasoning` ([concept-reasoning.md](concept-reasoning.md)), `depth` (unified `0–5` + separate `math_profile`), `presentation_structure` (adaptive block choice from [authoring_rules.md](../../../core/authoring_rules.md): `prose`, `list`, `table`, `subsection`, `aligned_derivation`, `adaptive_worked_example`, or `diagram`), `example_roles` ([example-engineering.md](../../blueprints/components/example-engineering.md)), `evidence_locators`, `visual_plan` (below, when a visual is evaluated or planned per [representations.md](representations.md)), and `completion_condition` (what the learner can trace, explain, predict or apply, with evidence in the finished passage).
- **Internal visual planning & provenance record *(reused inside the concept plan; never emitted as vault clutter)*:**

```yaml
visual_plan:
  visual_id: <id>
  concept: <concept-name>
  learning_objective: <exact relationship or decision the learner must understand>
  audience: <beginner | intermediate | advanced>
  priority: <essential | high_value | optional | unnecessary>
  coverage_status: <web_image | mermaid | both_distinct | nearby_visual_sufficient | table_or_math_preferred | unnecessary | unavailable_with_fallback>
  learner_inference: <decision or prediction the learner should make from visible evidence>
  required_elements: []
  preferred_visual: []
  avoid: []
  visual_type: <web-raster | mermaid-flowchart | mermaid-sequence | mermaid-state | mermaid-class | mermaid-er | mermaid-mindmap | mermaid-timeline | supplied-raster | none>
  provenance: <mathematical-plot | conceptual-illustration | verified-worked-example | simulation | experimental-result | external-reference | historical-photograph>
  placement: <exact anchor relative to prose>
  candidates_compared: <count and why selected image beat alternatives>
  image_inspection: <inspected | unavailable_unverified>
  asset_record: # required when visual_type is web-raster or supplied-raster
    media_type: web-raster
    format: <png | jpeg | jpg | webp>
    source_page: <verified-source-page-url>
    image_url: <verified-direct-image-url>
    creator: <stated creator/organization | site name>
    license: <stated license | not stated on source (personal study reference)>
    local_path: assets/<filename>.<ext>
    verification: [actual_raster_content, mathematical_relevance, asset_exists, attribution]
```
- **Internal mathematical dependency record *(for consequential formal relationships, kept out of vault YAML)*:**

```yaml
mathematical_relationship:
  formula_id: <id>
  role: <derived_relationship | identity | definition | assumption | theorem | approximation | empirical_law | algorithm_update | metric>
  dependencies: [<prereq-formula-or-identity-ids>]
  reasoning_unit: <objective shared by connected equations>
  visible_milestones: [<essential intermediate results>]
  derivation_location: <local-fold | visible-solution | canonical-reference | source-gap | inapplicable>
  verification: [<algebraic-consistency | numerical-example | shape-consistency>]
  canonical_section: <Heading Anchor>
```

Populate independent notes via [curriculum-discovery.md](curriculum-discovery.md) (within `source_permissions`), active `docs/blueprints/subjects/<p>.md` blueprint(s), and [subject-theory-profiles.md](../../blueprints/components/subject-theory-profiles.md) (only if activated for `general`/unregistered topics or non-STEM domains). Apply the three-tier prerequisite policy in [teaching_core.md](../../../core/teaching_core.md).

## 1A. Dynamic Educational Skeleton Builder & Pre-Drafting Validation Gate

Before generating any substantive prose (`AUTHOR-5`), construct an **internal topic-specific `educational_skeleton`** inside the request plan rather than forcing every topic through identical headings, fixed theory sequences, or boilerplate template sections:

```yaml
educational_skeleton:
  topic_classification:
    domain: <primary-subject>
    secondary_domains: []
    subdomain: <specific-subdomain>
    knowledge_types: [<10 granular types>]
    dominant_strategy: <skill-derived-teaching-strategy>
  sections:
    - section_id: <id>
      educational_purpose: <what learner capability this section builds>
      prerequisites: [<assumed-or-local-prerequisite-ids>]
      knowledge_types: [<section-level granular types>]
      teaching_strategy: <primary section strategy>
      micro_skeleton: <syntax | formula | procedure | algorithm | mechanism | experiment | proof | architecture | diagnostic | mixed>
      depth_profile:
        conceptual: <0-5>
        technical: <0-5>
        mathematical: <0-5>
        implementation: <0-5>
        visual: <0-5>
        example: <0-5>
        diagnostic: <0-5>
        practice: <0-5>
      required_examples: [<demonstration | discrimination | variation | diagnosis | transfer>]
      planned_misconceptions: [<concept-level error IDs from pedagogical-intelligence.md>]
      visual_needs: [<visual_id | none>]
      completion_condition: <observable learner capability + visible evidence in finished passage>
```

**Dynamic Module Assembly Operations:**
- **Select** only teaching modules, micro-skeletons ([concept-reasoning.md](concept-reasoning.md)), and visual/example types required by the topic's domain, subdomain, granular knowledge types, learner background, and objectives.
- **Remove** template modules or theoretical detours that do not unlock understanding, problem solving, or bug/mistake prevention.
- **Combine** adjacent modules when splitting them would create mechanical repetition or artificial subheadings.
- **Reorder** sections strictly by learner dependency order (`AUTHOR-3`) and skill progression (preserving source order under `M2`/source-anchored mode with inline prerequisite bridges).

**Pre-Drafting Skeleton Validation Gate (Must Pass Before `AUTHOR-5`):**
1. **Prerequisite topological order:** Zero forward references to untaught concepts, symbols, syntax tokens, operators, formulas, or APIs across sections and diagrams.
2. **Curriculum & objective completeness:** Every major learning objective, essential operation (programming), or question family (computational math) maps to an explicit section, visible teaching evidence, and meaningful learner demonstration (`mastery-design.md`).
3. **Educational relevance & domain fidelity:** Zero forced boilerplate headings, zero unrelated STEM/ML/coding machinery in non-STEM topics, and zero unrequested language overlays.
4. **Zero unnecessary content:** Tangential history, decorative theory sprawl, and redundant recaps are pruned before drafting begins.

### Scope & Resource-Budget Planning
Scale internal planning ceremony proportionally to request complexity rather than applying full chapter machinery to a 10-minute topic:

| Request Scope | Required Internal Plan Elements |
|---|---|
| **Single definition / card** | Learning objective + concrete example/counterexample |
| **Single algorithm / method** | Prerequisites, governing mechanism, step trace, failure conditions |
| **Complete chapter (`M1`/`M2`)** | Concept dependency graph, mathematical dependency order, coverage plan |
| **Multi-chapter collection** | Shared notation scope ledger, canonical concept ownership registry |
| **High-risk / disputed topic** | Claim-level evidence locators and verification plan |

Before drafting broad curricula, estimate total intellectual burden from: **core concept count, target depth, source complexity, artifact count, mathematical derivation load, practical implementation load, and distinct visual needs**.
- For focused requests, finish the complete learning unit at full target depth.
- For broad collections, partition cleanly at natural conceptual boundaries and verify completed chapters—if resource or context limits prevent finishing the entire curriculum, **disclose exactly what remains incomplete** rather than silently thinning later chapters or claiming full coverage.
- **Long-note continuity:** Maintain temporary internal awareness during generation of declared scope, learner starting knowledge, established concepts, remaining objectives, notation, assumptions, running examples, visual requirements, and unresolved questions so later sections stay consistent without degradation—never creating persistent planning files, registries, or executable state-management infrastructure.

### Audience, Scope & Presentation Preferences
- **Beginner:** Stronger local prerequisite bridges, one conceptual burden at a time, concrete examples beside definitions.
- **Advanced:** Higher causal/formal depth, boundary conditions, and technical qualifications without skipping necessary definitions.
- **Comprehensive:** Full mechanism depth, worked examples, evidence, and transfer, emitting companions per `artifact_policy` and `source_permissions`.
- **Compact (`M3`, `quick-summary`, `atomic-card`):** Narrow scope and high retrieval density while preserving governing conditions.
- **Lightweight presentation defaults (adapt without exposing bloated configuration):** Honor user or host preferences only where they affect output structure—heading numbering (`numbered` vs. `unnumbered` consistently per note), visual density (`essential_only` vs. `standard`), preferred diagram format (`mermaid` vs. verified web raster under `VIS-001` allowlist—never standalone SVG), optional proof collapse behavior (keeping declared learning-objective proofs visible), reading-width profile (`narrow_mobile` / `desktop`), and mathematical grouping preference—defaulting to adaptive judgment from content complexity.

## 2. Multidimensional Explanation Depth (0–5) & Mathematical Profile

Keep the **5 mathematical profiles** in [math_gates.md](../../../core/math_gates.md) separate (`Conceptual`, `Quantitative intuition`, `Working formulation`, `Derivation and mechanism`, `Formal reasoning`). Pair the **unified 0–5 mastery anchor** ([theory_quality_contract.md](../../../core/theory_quality_contract.md)) with an **8-Dimensional Concept Depth Vector (`0–5` per axis)** allocated individually to every major concept according to its educational importance and required learner capability:

| Depth Dimension | What `0–5` Controls (Allocated Per Concept, Not Globally Uniform) |
|---|---|
| **`conceptual`** | Plain-language intuition, mental models, causal mechanisms, and conceptual discrimination |
| **`technical`** | Exact syntax rules, language/system semantics, standards, units, and formal specifications |
| **`mathematical`** | Equations, derivations, proofs, bounds, validity hypotheses, and quantitative reasoning |
| **`implementation`** | Runnable code/circuits/procedures, API contracts, edge-case guards, and step execution |
| **`visual`** | Memory/circuit/geometric/timeline diagrams, curves, and visual observation walkthroughs |
| **`example`** | Progressive worked examples across demonstration, discrimination, variation, and transfer |
| **`diagnostic`** | Misconceptions, inline error blocks, failure-mode isolation, debugging, and sanity checks |
| **`practice`** | Guidance-faded exercises, prediction/tracing/construction drills, and independent transfer |

*Allocation rule:* High practical capability does not require uniform `5/5` abstract conceptual prose—e.g., *C Pointers* allocates `5` to `technical`, `implementation`, `visual` (memory layouts), `example`, `diagnostic`, and `practice`, `3` to `conceptual`, and `1` to `mathematical`, whereas *Abstract Algebra* allocates `5` to `conceptual`, `mathematical`, and `example` (proofs/counterexamples), `4` to `diagnostic`/`practice`, and `0` to `implementation`.

| Unified Depth | Observable Content Requirement |
|---|---|
| **0** | Outside scope (explicitly excluded) |
| **1** | Recognition (named and situated only) |
| **2** | Precise explanation (definition, ordinary-language meaning, concrete example, boundary) |
| **3** | Mechanism or reasoning (how and why it works step by step) |
| **4** | Analytical justification (assumptions, conditions, ideal-to-real limits, failure diagnosis) |
| **5** | Independent application & transfer (forward/reverse reasoning, unseen cases, cross-topic transfer) |

*(Actual learner mastery is measured separately via assessment responses—never claim a learner understands a subject merely because the authored note reached Level 4–5.)*

## 3. Selective Module Depth & Tool Selection

Use [module-catalog.md](../../blueprints/components/module-catalog.md) only for teaching moves serving the objective. Adapt each selected module proportionally (**Awareness 1–2 / Mechanism 3 / Analytical & Transfer 4–5**):
- **Proof & Formal Justification:** Activated by topic and objective across any appropriate master—**including `M4` worked proof construction and `M5` algorithm correctness proofs**.
- **Computational explanations:** Include educational code snippets only when they serve the objective. Honor the requested stack and verify standalone snippets in an external scratch directory when safe compilers/interpreters exist (otherwise label `Source and static review only; not compiled or executed here.`) per [the lab contract](experimental-lab.md).

## 4. Coherent Composition & Targeted Repair

Assign every definition, equation, example, and assumption one canonical home. Gather verified claims via [research-engine.md](../sourcing/research-engine.md) and [claim-verification.md](../sourcing/claim-verification.md) within [source-fidelity.md](../sourcing/source-fidelity.md), enrich dependency ordering and misconception placement via [pedagogical-intelligence.md](pedagogical-intelligence.md), and apply dependency-aware local repairs on review rather than regenerating unrelated sections.

## 1B. Companion Planning

Resolve this inside the existing request-level `artifact_plan`, after classification and source permissions, before loading a companion blueprint. Re-evaluate separately for every topic/subtopic; a broad domain label never determines eligibility alone.

1. Record `lab_eligibility: {domain, subdomain, knowledge_types, practical_objectives, decision, reason}`. Set `decision: include` when a meaningful objective requires implementation, computation, problem-solving, proof construction, experimentation, simulation, diagnostic operation or practical design. Purely conceptual humanities, history, philosophy, interpretation or argument comparison without a practical construction objective use `decision: omit`; retain analytical exercises in `mastery_pack`. Formal logic proof construction or quantitative historical analysis may qualify through their actual objectives. Do not invent activities to qualify a topic.
2. Apply explicit artifact selection, single-file, existing-layout, source and M5 nonduplication overrides. An explicit lab request still requires a meaningful practical scope; explain a mismatch rather than fabricate experiments. Record exclusions in `omitted_artifacts` with the reason (ineligible, user scope, source restriction, duplicate guide). No omission counts as a failed lab. Preserve preexisting user companions; remove stale links only within authorized revisions, never delete user files.
3. For included labs, extend the existing `educational_skeleton` with `lab_skeleton`: practical objectives and parent anchors; all major in-scope implementation operations, problem families, methods and application scenarios; selected investigation profile/modules; ordered activities with unique skill, prerequisites, difficulty, method, alternatives, artifact/output, verification and evidence status. Native modules may be numerical solving, proof construction, circuit analysis, code construction, simulation or experimental procedure. Choose modules rather than imposing four track headings. Map every essential practical family to an activity before drafting; justify exclusions against scope/source limits. Use the granularity of distinct learner operations, changing-geometry setups and application models, not just a broad module label: one volume example does not cover area and work setup, and one scalar record does not cover nested records and record collections. A combined activity may cover several families only when its actual worked steps perform each capability. Map evidence separately for each artifact; a guided lab or parent example cannot stand in for an independent assessment item. Reject repeated activities with no new capability. Validate foundational-to-advanced dependency order and coverage against parent learning objectives at AUTHOR-3/4.
4. For included mastery packs, record `assessment_plan` per [cheatsheet-interview.md](cheatsheet-interview.md): family/objective mapping, teaching anchors, category importance, independent difficulty counts, answer requirements and verification. Validate before drafting. Keep this planning internal, not a new learner-facing metadata file.
5. Main notes own prerequisites, foundational explanations and essential worked examples; labs own guided practical mastery and alternatives; assessment owns independent recall, method choice and examination answers. Use distinct examples; reuse only with a stated change in educational purpose (e.g., guided trace versus unseen fault diagnosis). No companion compensates for missing main-note teaching. If independent implementation is an objective, the main chapter must visibly construct a minimal concrete realization and explain its trace/check; vocabulary and formulas followed only by a link to lab code do not demonstrate that objective. Keep extensive variants, experiments and debugging in the lab rather than duplicating its whole program portfolio.
6. Generate navigation from planned deliverable members, then reconcile it against actually accepted/saved files at VERIFY-5/6, including MOCs and sibling links. Omitted/blocked companions have no placeholder links; each published companion links back to its actual parent and only published siblings. On partial writes reconcile links and disclose missing files.
