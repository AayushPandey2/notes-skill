# Subject Theory Blueprint: Databases

## Purpose

Teach Databases across **relational and non-relational data models, storage/indexing mechanics, query execution, and transaction concurrency**—qualifying storage and isolation behavior by database engine rather than treating SQL syntax as database theory.

## Core Theory Obligations

1. **Data Models & Relational Foundations:** Ground SQL queries in relations, tuples, keys, foreign-key integrity, normalization (1NF–BCNF/anomalies vs. denormalization trade-offs), and relational algebra. Where applicable, cover **non-relational models** (document, key-value, wide-column, graph) and when access-pattern locality justifies their trade-offs.
2. **Storage & Indexing (Engine-Qualified):** Explain pages/slotted storage, B+ tree vs. hash vs. LSM-tree trade-offs, clustered vs. secondary indexes, selectivity, and write/read/space amplification—qualifying engine-specific mechanics (e.g., PostgreSQL heap+MVCC vs. InnoDB clustered B+ tree vs. RocksDB LSM).
3. **Query Execution & Optimization:** Trace logical SQL evaluation order (`FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY`), scan vs. seek vs. join algorithms (nested loop, hash, sort-merge), and reading `EXPLAIN` plans.
4. **Transactions, ACID & Isolation:** Distinguish atomicity, consistency, isolation, and durability; trace dirty/non-repeatable/phantom reads and write skew across isolation levels (`READ COMMITTED`, `REPEATABLE READ`/Snapshot Isolation, `SERIALIZABLE`), MVCC vs. 2PL locking, and WAL crash recovery—noting engine-specific snapshot behavior.
5. **Common Pitfalls:** Address three-valued `NULL` logic, `COUNT(*)` vs. `COUNT(col)`, non-sargable predicates breaking index use, and N+1 queries.
6. **Beginner Progression, Syntax-First Queries, Visuals & Practice:** Follow [programming.md](programming.md) domain adaptability (no fixed code-to-theory percentage): establish prerequisite tables/relations first, teach generic SQL clause/DDL/DML syntax (`CREATE TABLE`, `JOIN ... ON`, `BEGIN`/`COMMIT`, constraints) with placeholders and minimal single-clause examples before multi-table queries, ground schema/indexing/concurrency mechanics in tiny concrete tables, include inline 5-part error blocks (three-valued `NULL` bugs, cartesian joins, missing `GROUP BY` errors, write-skew/deadlock traps) and misconception contrasts, pair B+ tree/LSM/MVCC layouts with concise native Obsidian `mermaid` diagrams, supplied raster figures, or verified web-sourced raster storage diagrams (`PNG`/`JPEG`/`WebP`) per [representations.md](../../procedures/authoring/representations.md) or compact version-chain traces, and trace one concrete `EXPLAIN` or two-transaction schedule before an independent diagnostic question.
