# Subject Theory Blueprint: Programming & Computer Science

## Purpose

Teach programming and computer science so a learner can independently **recognize a problem, understand the available constructs, select the right syntax, build a solution, trace and execute it, diagnose errors, debug failures, and apply the concepts to unfamiliar problems**. Practical education is defined by **independent learner capability**—never by code quantity, long programs, or reduced theory. Explaining *how* syntax works, *when* to use it, and *why* it behaves a certain way is essential practical theory; prune only abstract trivia unrelated to operational understanding and problem solving.

## 1. Mandatory Pre-Generation Coverage Plan (Internal)

Before drafting any CS chapter, establish an internal topic-specific coverage plan covering all 12 decisions (never emit this administrative checklist into the learner-facing note):

| Coverage Dimension | Internal Decision Required |
|---|---|
| **Learning objectives** | What the learner will independently build, trace, debug, and select |
| **Prerequisites** | Assumed baseline vs. unfamiliar local syntax requiring inline teaching |
| **Core concepts** | Mental models, semantics, invariants, and distinctions |
| **Syntax** | Unfamiliar forms, placeholders, required vs. optional tokens |
| **Operations** | Declaration, definition, initialization, assignment, access, modification, invocation, iteration, cleanup |
| **Variations** | Useful standard/exam/industry alternatives and trade-offs |
| **Worked examples** | Minimal fragments, individual operations, and progressive worked problems |
| **Errors** | Compile-time, runtime, logic, memory, boundary, and UB mistakes |
| **Misconceptions** | Likely false mental models and concrete counterexamples |
| **Visuals** | Verified web rasters, Mermaid flows, or memory layout tables |
| **Practice** | Prediction, fill-in-the-blank, construction, tracing, debugging, transfer |
| **Advanced content** | Material separated from the beginner core path |

## 2. Prerequisite & Dependency Mapping

Build a dependency map before drafting each chapter:
- **Visible `## Prerequisites and Scope` (Assumed vs. Local Syntax):** Whenever code, queries, commands, or simulators appear in **any** CS domain (including OS, Networking, Computer Architecture, Compilers, Automata, Software Engineering, DBMS, Cybersecurity, or AI/ML), declare an explicit visible **Assumed Programming Baseline** in the Main Note body (never hidden only in YAML frontmatter or collapsed inside `[!info]-`) listing every assumed host-language feature (`for`/`while`, comprehensions, `list`/`dict`/`set`, f-strings, exceptions, etc.).
- **Early observational demos:** If an introductory motivating snippet previews an unfamiliar operator, format specifier, or type modifier (such as `&x` to observe a memory address before pointers are taught), add an explicit 1-sentence syntax preview right above the snippet explaining what that single token means so beginners never hit unexplained code.
- **Zero untaught tokens, APIs, or forward-references (including tables & extensions):** Every keyword, qualifier (`const`, `restrict`, `static`, `inline`), header/constant (`<stdint.h>`, `SIZE_MAX`, `NULL`, `None`, `stderr`), parameter syntax (`param=default`, `*args`, `**kwargs`), import form (`import mod`, `from mod import name`), operator (`sizeof`, `offsetof`, `?:`), SQL DML statement (`UPDATE`, `DELETE`), host-language construct or stdlib API outside the declared baseline (`threading.Barrier`, `sqlite3`, `socket`, `ipaddress`, `OrderedDict`, `id()`, `.__name__`, generic `list[T]`, `lambda`, `assert`), standard function (`fprintf`, `realloc`, `memcpy`, `strcmp`, `abs`), pointer-depth/VLA form (`int **`, `int (*p)[cols]`), literal form (compound literals `(Type){...}`), and non-obvious output notation (`3e-06`) appearing in visible code, signatures, **comparison table cells, collapsible `[!note]-` extensions**, or prose must be explained in plain language **at or before first appearance** (never deferring an explanation until after a full program uses it, never forward-calling classes/structs/functions like `DFA`, `NFA`, `DNode *`, `size_t`, or `malloc` before their defining section, and never leaving standard terms like `lvalue`, `undefined behavior`, or `variadic function` unpacked). Run a deliberate **Code-Token Audit** over every snippet before finalizing.
- **Main-note self-containment:** Essential runnable demonstrations (e.g., `offsetof`, `#if`/`#elif`, macro expansion vs. `static inline`, minimal linked-list traversal/freeing, `Node **indirect` if tested in exercises) belong visibly inside the Main Theory Note—never deferred exclusively to the Experimental Lab or Cheat Sheet.
- **Brief targeted refreshers:** Provide concise inline refreshers only when needed—never repeat entire unrelated prerequisite chapters.

## 3. Mandatory Syntax-First Teaching Contract (Ban Unconditional Minimal-Program-First Openings)

**Never** open an unfamiliar language feature, operator, keyword, API, or construct with a complete runnable program (`main()` or multi-line script) before teaching its syntax and components. Follow the **Syntax** micro-skeleton ([concept-reasoning.md](../../procedures/authoring/concept-reasoning.md)) whenever introducing unfamiliar constructs:
1. **Purpose & Terminology First:** State the concrete problem the construct solves and define essential terms before code syntax.
2. **General Syntax Template:** Present the generic syntax using meaningful placeholders and clearly distinguish **required** elements from **optional** elements.
3. **Token-by-Token Explanation:** Explain every unfamiliar keyword, identifier, operator, parameter, delimiter, bracket, punctuation mark, type qualifier, and modifier that affects usage (e.g., `struct` keyword, tag name, member declarations, `{ ... }` scope/body, mandatory trailing `;`, and the difference between defining a type and creating an object; or `*` inside a pointer declaration `int *p` vs. unary `*p` dereference vs. `&x` address-of).
4. **Smallest Meaningful Concrete Fragment:** Follow the generic syntax with the smallest concrete single-operation snippet demonstrating that construct alone before combining operations.
5. **Separate Operations Before Full Programs:** Introduce variable declaration, initialization, access, and modification individually with exact expected behavior before combining them into a complete runnable program with exact verified outputs and execution traces.

*Contrastive standard:* Never open C Structures directly with `struct Student s = {101, "Aman", 90.0};` inside a full `main()` program before teaching the type-definition template `struct StructureName { data_type member1; data_type member2; };` and its components. Never open C Pointers directly with a full `swap(&a, &b)` program before teaching `&` address-of, pointer declaration `T *p`, `*p` dereference, `NULL`, and pointer assignment individually.

## 4. Internal Operation-Coverage Plan, Semantic Isolation & Confusing Constructs

Build an **internal Operation-Coverage Plan** for every programming topic before drafting, mapping all essential lifecycle operations and relevant combinations (`declaration`, `definition`, `initialization`, `assignment`, `access`, `modification`, `invocation`, `iteration`, `cleanup`, and combinations such as pointers-to-structs, arrays-of-pointers, or passing/returning structs):
- **Per-Operation Teaching Contract:** For every essential operation in the plan, teach **(1) exact syntax**, **(2) meaning of every component**, **(3) required preconditions**, **(4) expected behavior**, and **(5) language restrictions/pitfalls** using minimal independent fragments before combining them into verified complete programs.
- **Language-Semantic Isolation Rule:** Teach language-specific variations, valid alternatives, and idioms strictly under the active language's standard—**never** import semantics from unrelated programming languages (e.g., never describe C pointers as C++ references or Python object references, never imply C `struct` assignment deep-copies pointed-to heap buffers, never conflate JavaScript prototype delegation with classical class inheritance).
- **Confusing-Construct Comparison Tables:** Pair minimal independent examples with a compact comparison table distinguishing constructs beginners commonly confuse (e.g., `*` in declaration vs. `*` dereference vs. `&` address-of; `.` vs. `->`; `int *p[3]` vs. `int (*p)[3]`; `const int *p` vs. `int *const p`; `sizeof(arr)` vs. `sizeof(ptr)`; shallow vs. deep copy).
- **One Variation at a Time:** Demonstrate each major variation independently before combining multiple variations in one program.
- **Hard Untaught-Construct Rejection Gate:** **Reject** any programming draft if any example, runnable program, table cell, collapsed `[!note]-` extension, checkpoint, or practice exercise uses syntax, keywords, operators, headers, or library functions that were not adequately taught beforehand (outside explicitly declared assumed prerequisites or explicitly previewed tokens).

## 5. Progressive Complexity Architecture (Teaching Dependency Model)

Treat this sequence as a **teaching dependency model** (not a mechanical set of identical headings on every section), explicitly separating beginner, intermediate, and advanced learning paths where depth warrants it:

`Problem -> Concept & intuition -> General syntax -> Syntax explanation -> Minimal example -> Individual operations -> Syntax variations -> Combined example -> Complete program -> Execution trace -> Errors & debugging -> Alternative approaches -> Guided problem solving -> Independent practice -> Advanced applications`

Begin with the smallest example capable of showing essential behavior, progress through single-operation and combined examples to complete runnable programs, introduce a manageable amount of unfamiliar syntax at each stage, and follow foundations with intermediate tasks and advanced extensions.

## 6. Detailed Code & Library API Explanation Contracts

- **Every significant unfamiliar line:** Explain the purpose and behavior of every significant unfamiliar line, statement, and expression. Break composite expressions into sub-operations and evaluation order where non-obvious, explain *why* a type, operator, parameter, or control structure was chosen, and distinguish necessary code from defensive checks, stylistic choices, and optimizations. Never waste space re-explaining elementary syntax already established as mastered. Every inline code pattern shown inside an API box (e.g., an overflow guard before `malloc`) must itself be syntactically valid and free of undeclared identifiers (`sizeof(Type)` before `buf` is declared, or declare `Type *buf = NULL;` first).
  - *Example standard:* Never write `Telemetry *buf = malloc(MAX_SENSORS * sizeof(*buf));` without teaching the pointer declaration `Telemetry *buf`, `malloc`’s signature and `void *` return, `sizeof(*buf)`, the byte-count multiplication (and overflow guard `SIZE_MAX / sizeof(Telemetry)`), why `NULL` must be checked, how `buf[i]` indexes elements, ownership, and when/why `free(buf)` is required.
- **Library functions & APIs:** Never treat standard-library functions or APIs as magic. Before non-trivial use, teach: (1) signature and required header/import, (2) parameters and valid argument types, (3) return value and error signaling, (4) side effects, ownership, and restrictions, (5) a minimal concrete call, (6) common parameter mistakes and safer/better alternatives, verified against the active language standard or official documentation.

## 7. Execution Traces, First-Class Errors, Misconceptions & Debugging

- **Execution trace & dry-run architecture:** Trace state transitions using compact before/after tables or structured walkthroughs whenever variables, memory, pointers, recursion, loops, objects, or algorithm decisions change. For memory topics, show object identities, symbolic or illustrative addresses, references, member values, allocation state, and lifetimes; explain how final output emerges step by step, and ensure exact consistency with the corresponding code. Skip verbose traces for trivial one-line print programs.
- **Inline first-class error education (Mandatory 5-Part Format):** Teach realistic mistakes inline beside each major construct/operation rather than dumping them all at the end. Cover compile-time, runtime, logical, type, memory, boundary, and undefined behavior (UB), distinguishing guaranteed diagnostics from implementation-defined, unspecified, and undefined behavior:

  - **Incorrect code** *(tagged `// [INTENTIONALLY INVALID / BUGGY]` or `# [INTENTIONALLY INVALID / BUGGY]`)*
  - **Error:** `<exact verified diagnostic, labeled illustrative if not compiled, or runtime/logic symptom>`
  - **Reason:** `<language rule or mechanism explaining why it fails>`
  - **Correct code** *(focused fix)*
  - **Prevention:** `<concrete habit or rule preventing recurrence>`

- **Inline misconception detection:** Immediately after key explanations, address false mental models using: *(1) Incorrect mental model → (2) Correct mental model → (3) Concrete contrast example* (e.g., pointer vs. pointed-to object, type definition vs. object allocation, initialization vs. assignment, syntax vs. semantics, preprocessing vs. runtime execution, compilation success vs. correctness, and standard guarantee vs. observed compiler behavior).
- **Debugging methodology & diagnostic literacy:** Teach a systematic workflow—**symptom → minimal reproduction → diagnostic/tool inspection → root cause → targeted fix → retest**—using appropriate tools (`-Wall -Wextra -Wpedantic`, `-fsanitize=address,undefined`, GDB, Python tracebacks, browser DevTools, SQL `EXPLAIN`, packet/log tools).

## 8. Problem Recognition, Worked Solving, Alternatives, Edge Cases & Practice

- **Problem recognition & method selection:** Map common exam/exercise/engineering clues to the right construct, data structure, or algorithm via a concise decision guide, including traps where similar problems need different approaches.
- **Worked problem-solving architecture:** Follow **Problem statement & constraints → Reasoning & approach selection → Incremental code construction → Verified I/O & trace → Complexity/edge cases → Transfer to unfamiliar problems** (never jump straight from prompt to finished solution).
- **Alternative approaches & trade-offs:** Compare genuinely distinct, useful approaches (e.g., pass by value vs. pass pointer vs. return struct) across readability, difficulty, correctness, performance, memory, portability, and maintainability—distinguishing beginner, exam-friendly, and idiomatic production forms.
- **Edge cases & defensive programming:** Cover boundary inputs, empty states, overflow, and allocation failure incrementally; verify normal, boundary, and invalid cases; never imply a `NULL` check alone makes all subsequent pointer dereferences or bounds safe.
- **Practical exercises & learning scaffolding:** Progress from output prediction, fill-in-the-blank, and syntax construction to tracing, debugging, modification, and independent implementation (unable to succeed by copy-pasting), providing collapsed `> [!hint]-` before `> [!success]-` reasoned solutions.

## 9. Visuals, Computational Math & 15-Domain CS Adaptability

- **Visuals & multi-concept coverage:** Pair structured memory/byte-offset tables (for exact byte offsets and padding) **with** clean native Obsidian `mermaid` diagrams (for stack-to-heap `->` pointer relationships, `struct` vs. `union` layout contrasts, linked-node pointer chains, and build/execution pipelines) and/or verified web-sourced raster images (`PNG`/`JPEG`/`WebP`) when retrieval permits—strictly zero standalone/inline/converted SVGs or local generated plots. Keep Mermaid node labels concise (`2–7` words, never exceeding 7 words), **never use `<br/>` or HTML tags inside Mermaid node labels**, always use **`flowchart TD`** (top-down) whenever a diagram has 4 or more chained nodes so narrow `390px` screens never shrink `LR` diagrams into unreadable tiny text, and accompany **every** diagram and figure with: (1) pre-figure orientation + explicit observation prompt, (2) a concise caption, and (3) a post-figure walkthrough covering all key nodes/relationships shown.
- **Computational math & prose typography:** Define symbols, units, and assumptions before formulas for sizes, offsets, padding, bit operations, complexity, or recurrences; show worked calculations consistent with code and tables. Use plain Unicode arrows (`→`) in prose and tables rather than LaTeX `$\to$`/`$\implies$` outside multi-term mathematical expressions.
- **Domain adaptability across CS (No fixed practical-to-theoretical percentages):** Classify every CS topic by its genuine instructional nature rather than enforcing a single programming template or a fixed code-to-theory ratio:

| Domain | Primary Teaching Approach |
|---|---|
| **Programming languages** | Syntax, semantics, examples, errors, execution, and implementation |
| **Data structures** | Representation, operations, state transitions, implementation, and complexity |
| **Algorithms** | Problem recognition, reasoning, dry runs, correctness, complexity, and alternatives |
| **DBMS & SQL** | Schema, command syntax, queries, result tables, constraints, and transactions |
| **Operating systems** | System models, scheduling traces, process states, memory behavior, and commands |
| **Computer networks** | Protocol behavior, packet flow, architecture, configuration, and troubleshooting |
| **Computer architecture** | Datapaths, instruction execution, binary calculations, and hardware relationships |
| **Digital electronics** | Truth tables, circuit behavior, Boolean simplification, and worked designs |
| **Web development** | Syntax, rendered behavior, browser execution, interactions, errors, and implementation |
| **Software engineering** | Design decisions, requirements, architecture, testing, maintenance, and case studies |
| **Cybersecurity** | Authorized lab environments, defensive techniques, protocols, and safe experimentation |
| **Theory of computation** | Formal definitions, notation, construction methods, proofs, and problem solving |
| **Compiler design** | Grammar rules, tokenization, parsing, derivations, traces, and compiler diagnostics |
| **AI/ML & deep learning** | Intuition, mathematics, algorithms, geometric visuals, implementation, and experimentation |
| **Systems & DevOps** | Command syntax, configuration, operational workflows, logs, verification, and troubleshooting |

## 10. Technical Accuracy & Final-Code Verification

When host compilers/interpreters (`gcc`, `g++`, `clang`, `python3`, `node`, `rustc`, `javac`, `sqlite3`, etc.) are safely available, **compile and execute every final emitted standalone program and every exercise/lab solution verbatim**—including any `// [INTENTIONALLY INVALID / BUGGY]` or `# [INTENTIONALLY INVALID / BUGGY]` comment already on line 1—in an isolated temporary scratch directory outside the vault/repo. Verify:
- Exact `stdout`, `stderr`, exit codes, compiler warning flags, and **1-indexed line numbers**—never prepend a comment header *after* running compiler/sanitizer diagnostics, and verify every `"line N"` citation in ASan/compiler logs, prose, and exercise hints matches the exact emitted code block line-for-line (state the toolchain once cleanly rather than repeating badges on every snippet).
- **Runtime Structural-Invariant Assertions:** Whenever prose claims an internal runtime or memory property beyond printed text (for example, that a closure captures a non-`None` cell object via `__closure__` rather than reading a module global, or that two variables alias the same address/ID), add an explicit `assert` check in the scratch verification script verifying that exact structural invariant holds—never rely on printed output alone when scope/memory structure is claimed.
- **Include, snippet & defensive consistency:** Remove unused `#include` / `import` statements and unused list items, enforce every taught safety rule (such as `SIZE_MAX` integer-overflow guards using `sizeof(*ptr)` uniformly in both `n > SIZE_MAX / sizeof(*ptr)` and `malloc(n * sizeof(*ptr))`, and initializing out-parameters cleanly on error paths) consistently across Main Note, Lab, and Cheat Sheet solutions, verify every identifier and bug count stated in exercise prompts matches the starter code verbatim, and whenever showing a real compiler/sanitizer diagnostic (such as an ASan `heap-buffer-overflow`), show the exact minimal source code that produced that byte region and line number alongside it.
- Observed compiler diagnostics on intentionally invalid examples when feasible (label clearly if illustrative rather than observed).
- Exact distinction between standard-guaranteed behavior, ABI-specific conventions (never claim small `<= 16 B` structs are always copied `"onto stack"` when ABIs like SysV x86-64 pass them in registers—write `"into parameter storage (registers or stack)"`), and implementation-defined, unspecified, or undefined behavior (e.g., C11 member-wise struct assignment leaving padding bytes unspecified; non-active union bytes unspecified in C11 vs. UB in C++; never use `"atomically"` for ordinary single-threaded multi-field updates). Never describe UB as producing a guaranteed output or guaranteed crash.
- Label unexecuted partial syntax fragments (`Unexecuted fragment`), pseudocode, and `[INTENTIONALLY INVALID / BUGGY]` blocks cleanly; use `Source and static review only; not compiled or executed here.` only when no runtime check ran.

## Conditional Language Overlays (Activate Only for Requested Language)

| Language | Essential Semantics & Pitfalls to Ground in Syntax, Traces & Errors |
|---|---|
| **C** | Standard version (`C11`/`C17`), storage durations (automatic, static, allocated), declaration vs. definition, `typedef`, padding/alignment/`sizeof`/`offsetof`, pointers vs. arrays, `malloc`/`calloc`/`realloc`/`free` + `NULL` checks, dangling/wild pointers, preprocessor text substitution vs. runtime, and UB boundaries |
| **C++** | RAII & deterministic destruction, references vs. pointers, value categories, smart pointers, move semantics, and UB |
| **Python** | Name-to-object binding vs. mutation, `id`/aliasing, classes/instances/`self`/`__init__`, descriptors/dunder methods, mutable default traps, LEGB scope, exceptions |
| **Rust** | Ownership moves vs. `Copy`, `&T` vs. `&mut T` borrowing, lifetimes & compiler error diagnosis, `Option`/`Result` |
| **JavaScript / TS** | Lexical scope & closures, `this` binding, prototypes, event loop (call stack, Web APIs, microtask vs. macrotask queues), promises/`async`–`await`, TS compile-time erasure |
