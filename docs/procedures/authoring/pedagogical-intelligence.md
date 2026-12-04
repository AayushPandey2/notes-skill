# Pedagogical Dependency & Linking Guide

Load this only when a deep-study collection or multi-concept note needs dependency ordering, misconception placement, or cross-topic linking beyond [teaching_core.md](../../../core/teaching_core.md).

## Purpose & Activation

- **Purpose:** Organize multi-concept prerequisites cleanly, place targeted misconception corrections at the point of need, and maintain typed vault links without duplicating content.
- **Activation:** Multi-concept `M1`/`M2` planning via [adaptive-engine.md](adaptive-engine.md).

## Core Rules

1. **Dependency Mapping:** Separate prerequisite order (`essential`, `supporting`, `extended background` per [teaching_core.md](../../../core/teaching_core.md)) from chapter layout. Order independent curricula topologically on `essential` dependencies; break cycles by explaining a shared foundation first. In source-ordered notes, preserve source order and insert concise local prerequisite bridges before use.
2. **Concept-Level Misconception Discovery & Inline Placement:** Make misconception discovery an explicit **`AUTHOR-2`/`AUTHOR-3` planning responsibility** inside `educational_skeleton.sections[].planned_misconceptions` ([adaptive-engine.md](adaptive-engine.md))—never a generic *"Common Mistakes"* section tacked on after drafting. Classify planned misconceptions across **5 Diagnostic Categories**:
   - `conceptual_misunderstanding` (false mental model of what an entity or law means)
   - `syntax_mistake` (invalid token, precedence, delimiter, or language-grammar confusion)
   - `invalid_mathematical_operation` (violated domain, sign, quantifier, or algebraic rule)
   - `method_selection_error` (picking an unsuitable formula/algorithm from a deceptive cue)
   - `incorrect_assumption` (hidden idealization, boundary, or cross-language semantic transfer)
   Place each correction **directly beside the concept or decision that triggers it** using the **4-Part Inline Misconception Treatment** (written in calm natural prose/contrasts without asserting the reader holds the error, inventing frequency stats, or leaking internal labels): **(a)** what a learner might incorrectly believe, **(b)** *why* that belief is tempting, **(c)** *why* it fails (with a minimal counterexample), and **(d)** how to correct it (corrected demonstration). Pair key concepts with **prerequisite-safe diagnostic exercises** that expose these misunderstandings without relying on any syntax, symbol, or rule not already taught in the note. Require subject-specific factual review before promoting any new reusable misconception.
3. **Cross-Topic Vault Linking:** Connect related concepts using typed relationships (`builds_upon`, `generalizes`, `contrasts_with`, `applies`) against existing or planned vault notes (`nexttopics`). Keep essential explanations local; never turn every technical term into a link.
4. **Dependency-Aware Local Repair:** On review via [verification-checklist.md](../review/verification-checklist.md), repair the defective span and any dependent downstream explanations, examples, or bundle companions without regenerating unaffected sections.
