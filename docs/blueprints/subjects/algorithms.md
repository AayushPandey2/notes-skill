# Subject Theory Blueprint: Algorithms & Data Structures

## Purpose

Teach Algorithms and Data Structures through **problem representation, problem-family-specific correctness arguments, complexity/memory trade-offs, and failure analysis** rather than memorized code templates.

## Core Theory Obligations

1. **Problem & Representation:** State exact input/output contracts, preconditions (e.g., sorted order, non-negative weights, DAG), and how data representation shapes supported operations.
2. **Problem-Family-Specific Correctness:** Match the correctness argument to the algorithm family rather than forcing one generic loop-invariant template everywhere:
   - *Iterative / searching / pointers:* Loop invariants (initialization, maintenance, termination).
   - *Recursive / divide-and-conquer:* Structural/strong induction and base-case progress.
   - *Greedy:* Greedy-choice property (exchange argument) and optimal substructure.
   - *Dynamic programming:* Overlapping subproblems, optimal substructure, state/transition recurrence, topological/base-case ordering.
   - *Graph algorithms:* Reachability/cut/cycle/relaxation invariants and negative-weight/cycle preconditions.
   - *Data structures:* Structural & balance invariants plus **amortized analysis** (aggregate, accounting, or potential method) where relevant.
3. **Complexity & Memory Models:** Introduce **every** asymptotic class used anywhere in the chapter (`$O(1)$`, `$O(n)$`, `$O(n^2)$`, `$O(n + m)$`) together before first appearance, derive time and auxiliary space complexity (best/average/worst/amortized, unpacking terms, boundary values, assumptions, and exact summation endpoints on cited probe/doubling bounds), distinguish asymptotic complexity from constant factors and cache/memory-hierarchy behavior, and explain *why* a baseline bottlenecks before introducing the optimization.
4. **Transfer & Failure Modes:** Show how invariants generalize (e.g., binary search to monotonic predicates), and diagnose off-by-one errors, integer mid-overflow, stale states, and broken preconditions.

## Conditional Topic-Family Overlays
- *Searching & Sorting:* Stability, in-place vs. auxiliary memory, comparison lower bounds ($\Omega(n \log n)$) vs. non-comparison assumptions.
- *Trees & Heaps:* Height/balance invariants, recursive subtree contracts, heapify $O(n)$ vs. $O(n \log n)$ analysis.
- *Graphs:* Adjacency list vs. matrix trade-offs, BFS shortest unweighted paths, DFS discovery/finish structure, relaxation invariants.
- *DP & Greedy:* State definition, transition DAG/topological order, memoization vs. tabulation; greedy exchange proof vs. counterexample.
- *Beginner Progression, Visuals & Practice:* Follow the domain-adaptive CS methodology in [programming.md](programming.md) (no fixed code-to-theory percentage): map prerequisites before drafting, introduce unfamiliar language/API/notation syntax before full implementations, trace a small concrete example (4–6 elements or tiny graph) before formal invariants/recurrences, include inline 5-part error/edge-case blocks and misconception contrasts, pair tree/graph/algorithm concepts with concise native Obsidian `mermaid` diagrams, supplied raster figures, or verified web-sourced raster diagrams (`PNG`/`JPEG`/`WebP`) per [representations.md](../../procedures/authoring/representations.md) (never standalone `.svg`, locally generated plots/PNGs, AI image generators, or ASCII graphs) alongside explicit state tables, and progress from a worked trace to an independent variant or edge-case check.

## Domain Skills, Misconceptions & Quality Bar
- **Preferred progression & method selection:** Problem contract & representation $\to$ recognition cues comparing competing paradigms (e.g., greedy vs. DP vs. divide-and-conquer vs. BFS/Dijkstra with look-alike counterexamples) $\to$ baseline limit $\to$ state trace $\to$ family-matched correctness proof $\to$ complexity/memory analysis $\to$ edge cases & verified implementation.
- **Characteristic misconceptions:** Assuming greedy works without an exchange argument; conflating asymptotic $O(\cdot)$ bounds with wall-clock speed; applying Dijkstra to negative weights or binary search to non-monotonic predicates; overlooking integer overflow or empty/single-element boundaries.
- **Subject quality criteria:** Exact preconditions, family-specific correctness proof, verified state traces matching code, and independent unlabeled transfer tasks.
