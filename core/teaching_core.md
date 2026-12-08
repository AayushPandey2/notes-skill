# Teaching Core and Theory Quality

**When to load:** Load for substantive notes (`M1`, `M2`, `M4`, `M5`, `M7`, and video notes). Skip for compact `M3` sheets unless deep theory is requested.

## Instructions

### Depth-Preservation Guard

Keep full chapter length, complete derivations, and unhurried explanations in every `deep` note. Match late-section worked depth to early-section depth. Teach every concept named in `## Learning Objectives` and every heading completely inside that section, and either work an example or state an explicit scope limit for every taxonomy case listed in tables. Close every learning derivation at the trainable target parameters, and fulfill every forward promise. Solve or directly answer the opening motivating scenario inside the chapter; never leave an opening hook unresolved.

If an objective asks to *"distinguish"* or *"compare"* items, include a table contrasting every named item. Never settle for a passing mention.

### Whiteboard-Mentor Voice and Story-Arc Flow

Explain what each equation or code block computes in plain English before displaying it. Expand every acronym and define every term, signal, symbol, and numeral-base rule at or before first use, including inside Prerequisites, tables, and `> [!example]- Deep Dive:` folds. Bridge explicitly from scalar examples to matrix or spectral notation before writing operator bounds. Match every `> [!example]- Deep Dive:` title to the exact principle proved inside its body. If a deep-dive term exceeds the learner's level, gloss it in plain English or use a beginner proof.

Ban shortcuts such as `"obviously"`, `"trivially"`, `"simply"`, `"naturally"`, `"it is easy to see"`, or `"recall that..."`. Introduce one new abstraction per subsection. End each `##` section with one bridge sentence motivating the next section.

### Five Zero-Tab Self-Containment Anchors

Keep essential practice, worked examples, and core code inside the main `deep` note. Never emit `[[00 - Map of Contents]]` or companion wikilinks unless those exact files are created in the same run.

1. **Quick Refresh:** Add an inline 4-line prerequisite bridge before first use. Teach `Essential` items visibly, `Supporting` items inline or in `> [!note]-`, and link `Extended` items.
2. **Three-Tier Worked Ladder:** Progress from a minimal toy case to a realistic case, then an edge case.
3. **How to Spot It:** Add a 3-column Recognition Matrix (`Pattern | Method | Watch-Out`) using only taught terms. Keep operations distinct—never conflate parameters with gradients or related terms.
4. **When This Breaks:** Give a counterexample and a 3-column table (`Wrong Belief | Why It Fails | Exact Truth`) without untaught objects or methods.
5. **2-Minute Spaced-Recall Cheat Card:** End substantive notes with a compact recall card. Never introduce untaught terms in Cheat Cards or summary tables. Teach every table property and scope-limit heuristic in main prose first. Define any regime-limit term inline when deferred to later chapters.

### Pause and Predict Plus Expert Anchors

Keep checkpoints and at least two *Pause and Predict* prompts (including non-visual prompts before major equations or outputs) visible at top level, and follow each with a sibling top-level `> [!success]- Answer` fold (never nested inside another callout). Leave zero unanswered questions.

Include one real-system mapping showing concrete objects, operations, and model limits. Add a 2-sentence *Practitioner Heuristic* for each major topic.

## Examples

### Golden Excerpt (Target Rhythm)

````markdown
Suppose a delivery router must pick the shortest stop order across five cities without testing all 120 routes. Dynamic programming stores the shortest path to each visited subset so we never solve the same subproblem twice.

Think of this cache like writing mile markers on a paper map instead of re-measuring every road. This analogy breaks down when edge weights change mid-trip, because cached subpaths turn stale.

Before updating the table, compute the lowest cost to reach city `j` after visiting set `S`:

$$
\begin{aligned}
\text{dp}[S][j] &= \min_{i \in S,\; i \neq j} \bigl(\text{dp}[S \setminus \{j\}][i] + w(i, j)\bigr)
\end{aligned}
$$

Trace three cities with $w(0,1)=2$, $w(1,2)=3$, and $w(0,2)=10$. Set $\text{dp}[\{0,1\}][1] = 2$, then test $i=1$ to get $\text{dp}[\{0,1,2\}][2] = 5$.

> [!example]- Deep Dive: Why Optimal Substructure Holds Here
> Any shortest prefix inside `S` must stay optimal for `S \ {j}` (`\setminus` means set difference). Replacing a longer prefix lowers total cost while keeping `w(i, j)` fixed.
````
