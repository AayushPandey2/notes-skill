---
topic: Binary Search Tree Invariant
tags:
  - topic/bst
  - subject/data-structures
note_type: study-notes
---

# Binary Search Tree (BST) Invariant

In a binary search tree, every node $x$ stores a key $x.\text{key}$ such that:
- All keys in $x$'s **left subtree** are strictly less than $x.\text{key}$ (for distinct-key BSTs).
- All keys in $x$'s **right subtree** are strictly greater than $x.\text{key}$.

## Common Trap: Local Parent Check vs. Subtree Bounds

Checking only `left.key < x.key < right.key` at each node is **insufficient** to verify a valid BST, because a node deep in the right child's left subtree could violate the ancestor bound. Validating a BST requires propagating lower and upper `(min, max)` bounds down the recursion.
