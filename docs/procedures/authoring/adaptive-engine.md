# Instructional Planning, Scope Budgeting & Unified Depth Scale

Use §0 on every authoring route. Use later sections when substantive planning is active. The [master registry](../../dispatch/master-registry.yaml) owns format, artifact selection, knowledge-type paths, and `knowledge_type_aliases` when normalizing older terminology. The [subject registry](../../dispatch/subject-registry.yaml) maps subject profiles.

## 0. Educational approach before drafting

In the existing request plan, determine what the learner must be able to do. Infer a reasonable level, scope, and use case if the request leaves them open. When teaching a focused subset of a broad topic, align the title or an early scope statement with what the learner will actually be able to handle. Keep this brief for a lookup, a single given problem, or a strict excerpt. Complete it after format, source permissions, and the primary subject are resolved, and before ordering or drafting the lesson.

Record these decisions internally in the existing plan:

- **Context:** subject, topic, intended learner, prerequisite knowledge, and expected exam or use.
- **Objective and demand:** observable learning objective and primary demand, with supporting demands where they change how the learner should be taught. Consider conceptual, problem-solving, mathematical, practical, visual, procedural, computational, memorization, analytical, historical, argumentative, experimental, and linguistic work. A subject can span several demands.
- **Approach & Practical-to-Theoretical Balance:** Set teaching mechanism(s), order, and an explicit **Practical-to-Theoretical Balance** independently for each topic rather than forcing one uniform theory-heavy layout across disciplines:
  - *Procedural / Computational Mathematics* (calculus, linear algebra computation, ODEs, transforms, probability computation): target **~70–80% practical problem-solving / 20–30% supporting theory**—lead with recognition cues, essential formulas, 3-tier worked examples, alternative methods, valid shortcuts with failure boundaries, mistakes, and graded practice.
  - *Practical Programming & Software Construction* (language features, pointers/memory, data structures in code, concurrency, APIs): target **~70–80% practical code, verified outputs, execution traces & debugging / 20–30% supporting theory**—lead with a minimal runnable program, exact output, state trace, progressive programs, compiler/runtime debugging, and common bugs.
  - *Applied / Hybrid Quantitative & Systems* (machine learning, deep learning, ECE circuits, numerical physics, applied cybersecurity): target **~50–70% worked calculations, traces, circuits/code & attack-defense scenarios / 30–50% underlying physical/mathematical/security theory**.
  - *Conceptual / Proof-Based / Systems Theory* (proof math, OS/networking/computer architecture theory, conceptual sciences): target **~30–50% concrete examples, proofs-as-practice, and state/packet traces / 50–70% conceptual mechanisms and formal reasoning**.
- **Coverage & Content Efficiency Rule:** Essential theory, relevant worked examples and question families, representations, independent exercises, memory or reconstruction aids, and revision. Maximize learning efficiency per reading minute: **prune non-essential theory**, decorative background, and repetitive recaps that do not directly improve conceptual understanding, problem solving, or code correctness—while **never** omitting essential prerequisites, derivations needed for understanding, or intermediate reasoning steps. Respect source boundaries, and record any essential gap that permitted materials cannot support.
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
  omitted_artifacts: []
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

Populate independent notes via [curriculum-discovery.md](curriculum-discovery.md) (within `source_permissions`), active `docs/blueprints/subjects/<p>.md` blueprint(s), and [subject-theory-profiles.md](../../blueprints/components/subject-theory-profiles.md) (only if activated for `general`/unregistered topics). Apply the three-tier prerequisite policy in [teaching_core.md](../../../core/teaching_core.md).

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

## 2. Unified Theory Depth Scale (0–5) & Mathematical Profile

Keep the **5 mathematical profiles** in [math_gates.md](../../../core/math_gates.md) separate (`Conceptual`, `Quantitative intuition`, `Working formulation`, `Derivation and mechanism`, `Formal reasoning`). Use **one unified 0–5 theory depth scale** across planning, curriculum coverage, and adversarial review:

| Level | Observable Content Requirement |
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
- **Computational explanations:** Include non-executed educational snippets only when they serve the objective. Honor the requested stack and use the applicable static checks in [the lab contract](experimental-lab.md).

## 4. Coherent Composition & Targeted Repair

Assign every definition, equation, example, and assumption one canonical home. Gather verified claims via [research-engine.md](../sourcing/research-engine.md) and [claim-verification.md](../sourcing/claim-verification.md) within [source-fidelity.md](../sourcing/source-fidelity.md), enrich dependency ordering and misconception placement via [pedagogical-intelligence.md](pedagogical-intelligence.md), and apply dependency-aware local repairs on review rather than regenerating unrelated sections.
