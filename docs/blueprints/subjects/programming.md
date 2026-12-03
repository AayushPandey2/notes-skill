# Subject Theory Blueprint: Programming & Computer Science

## Purpose

Teach programming through **executable practice, state traces, compiler/runtime verification, and progressive debugging**, while keeping theoretical CS topics concepts-plus-traces. Never treat practical language chapters as semantics encyclopedias—teach just enough underlying theory to explain *why* code behaves or fails as observed, and never cross-contaminate semantics across languages.

## Two-Mode Router & Practical-to-Theoretical Balance

Resolve the CS mode before outlining:

1. **Mode A — Practical Programming (~70–80% practical code, traces & debugging / 20–30% supporting theory):**
   *Applies to:* Language mechanics (`C`, `C++`, `Python`, `Rust`, `JS/TS`, `Java`, `Go`), pointers/memory allocation, ownership/borrowing, closures/decorators, concurrency APIs, data-structure implementations, file/error handling.
   - **Scope & Efficiency (~480–680 lines):** Keep Mode A practical chapters tight and focused. Unpack every new language helper, type, format specifier, macro, or keyword variant at **first appearance** (`size_t`, `%zu`, `offsetof`, `typedef`, `SIZE_MAX / elem_size` overflow reasoning, function-linkage `static` vs. storage-duration `static`) without skipping or forward-referencing. Never test untaught indirection patterns (such as pointer-to-caller-pointer `T **` out-parameters) in checkpoints unless taught visibly first.
   - **Sequence:**
     1. **Minimal Runnable Program First (5–15 lines):** Open right after intuition with a tiny, complete program that compiles cleanly (`-Wall -Wextra` / `rustc` / `python3`) paired with its **exact verified output**. State the exact compiler/runtime toolchain **once** in a concise setup note or closing verification line rather than stamping repeated `(gcc ..., zero warnings)` badges on every single code block, and never leak internal verification-harness phrasing (`"compiled and run in a standalone harness"`).
     2. **Step-by-Step Execution Trace & Focused Supporting Theory:** Trace stack/heap memory, bindings, or variable state line by line (keeping alignment/padding terminology synced with first use—no forward references to later alignment sections!), explaining *why it behaves this way* concisely beside the trace. Check allocation failure (`NULL` / `Option` / `Result`) consistently across runnable examples.
     3. **Progressive Program Complexity & Alternative Implementations:** Step from minimal $\to$ realistic multi-function usage with boundary/`NULL`/error handling $\to$ solving the same task two valid ways and comparing when each idiom fits best (explaining performance terms like CPU cache locality in one plain sentence).
     4. **Debugging Exercises (Intentionally Broken Code):** Include 1–2 realistic defective snippets clearly tagged `// [INTENTIONALLY INVALID / BUGGY]` (never mixed silently with valid code!), paired with the **exact verified compiler error or buggy runtime output**, root-cause diagnosis, and **concise focused diff/fixed function** isolating the exact single fix (avoid reprinting 30-line boilerplate headers and never silently swap allocators like `malloc` to `calloc` when fixing a `sizeof` bug).
     5. **Common Mistakes, Question Patterns & Real Applications:** Predict-the-output drills, spot-the-bug tasks (hints/solutions in collapsed folds), and concise real-world engineering use cases—without duplicating a full Mistakes summary table right beside a closing Mental Model covering the same rules.
2. **Mode B — Theoretical & Systems CS (~50–70% conceptual/formal mechanisms / 30–50% concrete execution, scheduling, or packet traces):**
   *Applies to:* OS scheduling/virtual memory, computer architecture, networking protocols, distributed consensus, asymptotic complexity/algorithm theory (load matching `algorithms.md` / `operating-systems.md` / `networking.md` when primary). Still require concrete numerical/state traces rather than pure prose abstractions.

## Code Verification & Honest Labeling Contract

Whenever host compilers or interpreters (`gcc`, `g++`, `python3`, `node`, `rustc`, `javac`) are available and safe, **compile and execute every standalone program** inside an isolated temporary scratch directory outside the vault/repo to verify exact `stdout`, `stderr`, exit codes, edge cases, and compiler diagnostics. Clearly label code categories:
- **Verified Runnable Program:** Complete standalone program compiled/run with the stated toolchain (e.g., `gcc -std=c11 -Wall -Wextra`, `python3`, `rustc`); reported output matches observed output verbatim.
- **Unexecuted Fragment / Pseudocode:** Illustrative partial snippet or abstract algorithm; explicitly mark if not compiled/executed as a unit.
- **Intentionally Invalid / Buggy Snippet:** Explicitly tagged `# [INTENTIONALLY INVALID / BUGGY]` (or `// [INTENTIONALLY INVALID / BUGGY]`) with verified error message or failure symptom.
If no compiler/interpreter is available on the host, verify syntax/types statically and state `Source and static review only; not compiled or executed here.`—never claim code compiled or passed without real execution evidence.

## Conditional Language Overlays (Activate Only for Requested Language)

| Language | Essential Semantics & Pitfalls to Ground in Traces |
|---|---|
| **C** | Storage durations (automatic, static, allocated), pointer provenance, `malloc`/`calloc`/`realloc`/`free` failure (`NULL`) checks, `sizeof` dereferenced target, dangling pointers & undefined behavior (UB) |
| **C++** | RAII & deterministic destruction, references vs. pointers, value categories (`lvalue` / `xvalue` / `prvalue`), smart pointers (`unique_ptr` / `shared_ptr`), move semantics & UB |
| **Python** | Name-to-object binding vs. mutation, `id`/aliasing, mutable default traps, LEGB lexical scope, closures/late binding, exception handling vs. CPython-specific details |
| **Rust** | Ownership moves vs. `Copy`, immutable (`&T`) vs. single mutable (`&mut T`) borrows, lexical/NLL lifetimes & compiler error diagnosis (`E0382`, `E0502`), `Option`/`Result` ergonomics |
| **JavaScript / TS** | Lexical scope & closures, `this` binding, prototype chain, microtask/macrotask event loop vs. ECMAScript semantics, TS structural compile-time types |

## Visuals & Practice Progression

Pair memory layouts, call stacks, ownership moves, or state transitions with concise native Obsidian `mermaid` diagrams or verified open-web raster diagrams (`PNG`/`JPEG`/`WebP`) per [representations.md](../../procedures/authoring/representations.md) (never standalone `.svg`, locally generated plots, or ASCII-art graphs)—and tie every diagram label directly to lines in the verified code trace. Include at least one predict-output, modify, and fix-the-bug exercise with collapsed `[!hint]-` and `[!success]-` solutions.
