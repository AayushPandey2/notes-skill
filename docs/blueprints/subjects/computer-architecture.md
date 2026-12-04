# Subject Theory Blueprint: Computer Architecture

## Purpose

Teach Computer Architecture through **instruction semantics, datapath/control execution, pipelining/hazards, and memory-hierarchy trade-offs**.

## Core Theory Obligations

1. **ISA & Data Representation:** Instruction formats, addressing modes, two's complement/IEEE-754 bit representations, endianness, and ABI calling conventions.
2. **Datapath, Control & Pipelining:** Single-cycle vs. pipelined execution (qualifying the classic 5-stage `IF/ID/EX/MEM/WB` pipeline as a common **educational model**, not a universal CPU design), structural/data/control hazards, forwarding vs. stalling, branch prediction, and CPI/speedup (Amdahl's law).
3. **Memory Hierarchy & Parallelism:** Temporal/spatial locality, cache geometry (direct-mapped, set-associative, tag/index/offset fields), hit/miss/write policies, virtual-to-physical translation, SIMD/SMT/multicore coherence (MESI).
4. **Beginner Progression, Visuals & Worked Traces:** Follow [programming.md](programming.md) domain adaptability (no fixed code-to-theory percentage): close binary/logarithmic/bit-width prerequisites before cache/ISA formulas, define symbols and bit-field units before equations, motivate hardware structures with a concrete instruction-execution or memory-access scenario, include inline misconceptions (e.g., hit rate vs. AMAT, byte offset vs. block size, hazard stall vs. forwarding), pair datapath/pipeline/cache concepts with concise native Obsidian `mermaid` diagrams, supplied raster figures, or verified web-sourced raster architecture diagrams (`PNG`/`JPEG`/`WebP`) per [representations.md](../../procedures/authoring/representations.md) alongside cycle/address-breakdown tables, and work one complete numerical trace (tag/index/offset split across sequential accesses, or CPI stalls) before an independent exercise.
