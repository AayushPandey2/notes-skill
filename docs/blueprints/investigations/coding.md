# Programming Language Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md). (For Data Structures & Algorithms, use [algorithms.md](algorithms.md).)

## Applicability & Shared Fixture
Applies to language constructs, type systems, ownership/lifetimes, concurrency primitives, and API semantics. Define I/O types, mutability/lifetime rules, and one concrete miniature program state once, strictly honoring the user's requested language (never force ML splits or unsolicited Rust/multi-language stacks).

## Practical Realizations (Guided Experimental Progression)
Never open a programming lab with an unexplained complete program when core syntax is unfamiliar; verify that every required syntax element, operator, and API is already taught in the parent note or unpacked syntax-first locally (zero untaught constructs in challenges). Progress cleanly through **Objective → Prerequisites → Environment & setup (exact toolchain/flags) → Problem statement → Prediction → Step-by-step implementation (explaining design choices) → Execution → Observation & interpretation → Controlled modification → Error/failure investigation (`// [INTENTIONALLY INVALID / BUGGY]` with diagnostic literacy) → Independent challenge**:
1. **Incremental Construct & Operation Lab:** Build from a single-operation fragment to a verified working program matching the parent Operation-Coverage Plan, having the learner predict output before running and observing memory/state transitions.
2. **Controlled Modification & Idiomatic Alternative:** Modify constraints or swap to a valid alternative idiom in the requested language, comparing memory, performance, and readability trade-offs experimentally.
3. **Diagnostic Investigation, Edge Cases & Independent Challenge:** Trigger and interpret real compiler warnings, sanitizer/debugger output, or boundary failures (aliasing, `NULL`/bounds, overflow, lifetime/UB), apply targeted fixes, re-verify, and pose coverage-driven **Independent Exercises** (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
Trace types, lifetimes/ownership transfers, stack/heap or scope semantics, edge cases, and failure modes. When a host compiler/interpreter is safely available, compile and execute every standalone program and reference solution verbatim in an isolated temporary scratch directory (`code_execution: verified_scratch`) and record exact observed outputs and toolchain; use **`Source and static review only; not compiled or executed here.`** (`code_execution: not_performed`) only when no safe runtime verification occurred.

## Scope and Professional Solutions
Map every major operation, implementation pattern and realistic application in the requested scope to a progressive activity. Before complete solutions explain problem understanding, algorithm design, required syntax and implementation strategy. Include dry runs, exact outputs and state/memory traces where relevant, alternatives and time/space complexity with stated assumptions. Cover relevant compiler errors, logical defects, runtime failures and boundary inputs; show symptom → hypothesis → isolation → correction → rerun. Do not manufacture compiler diagnostics or claim undefined behavior has a portable exact output. Complete professional programs require proper structure, input contracts, boundary handling and a runnable entry point; safe available execution checks the final verbatim code, including reference answers.
