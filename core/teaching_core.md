# Teaching Core and Theory Quality

**When to load:** Load for substantive notes (`M1`, `M2`, `M4`, `M5`, `M7`, and video notes). Skip for compact `M3` sheets unless deep theory is requested.

## Instructions

### Depth-Preservation Guard

Keep full chapter length, complete derivations, and unhurried explanations in every `deep` note. Match late-section worked depth to early-section worked depth. Never compress late sections into thin bullet summaries.

### Whiteboard-Mentor Voice and Story-Arc Flow

Explain what each equation or code block computes in plain English before displaying it. Ban expert shortcuts such as `"obviously"`, `"trivially"`, `"simply"`, `"it is easy to see"`, or `"recall that..."`.

Introduce one new abstraction per subsection. End every major `##` section with one bridge sentence or question motivating the next section.

### Five Zero-Tab Self-Containment Anchors

Make every main note self-contained so learners never jump to another file to follow core reasoning:

1. **Quick Refresh:** Add an inline 4-line prerequisite bridge before first use. Teach `Essential` items visibly, `Supporting` items inline or in `> [!note]-`, and link `Extended` items.
2. **Three-Tier Worked Ladder:** Progress from a minimal toy case to a realistic case, then a twisted or edge case.
3. **How to Spot It:** Add a 3-column Recognition Matrix (`Pattern | Method | Watch-Out`) after teaching the methods.
4. **When This Breaks:** Give a concrete counterexample and a 3-column table (`Wrong Belief | Why It Fails | Exact Truth`).
5. **2-Minute Spaced-Recall Cheat Card:** End substantive notes with a compact recall card covering key rules, cues, and traps. Never introduce new terms here.

### Pause and Predict Plus Expert Anchors

Place one brief *Pause and Predict* check (visible prompt plus collapsed `> [!hint]-` and `> [!success]-`) after each major turning point.

Include one real-system mapping showing concrete objects, operations, and model limits. Add a 2-sentence *Practitioner Heuristic* for each major topic.

## Examples

### Golden Excerpt (Target Rhythm)

````markdown
Suppose a delivery router must pick the shortest stop order across five cities without testing all 120 routes. Dynamic programming stores the shortest path to each visited subset so we never solve the same subproblem twice.

Think of this cache like writing mile markers on a paper map instead of driving back to the depot to re-measure every road. This analogy breaks down when edge weights change dynamically mid-trip, because cached subpaths turn stale.

Before updating the table, we compute the lowest cost to reach city `j` after visiting set `S` by testing every valid previous stop `i`:

$$
\begin{aligned}
\text{dp}[S][j] &= \min_{i \in S,\; i \neq j} \bigl(\text{dp}[S \setminus \{j\}][i] + w(i, j)\bigr)
\end{aligned}
$$

Trace three cities with $w(0,1)=2$, $w(1,2)=3$, and $w(0,2)=10$. First set $\text{dp}[\{0,1\}][1] = 2$. Next test $i=1$ to set $\text{dp}[\{0,1,2\}][2] = 2 + 3 = 5$.

> [!example]- Deep Dive: Why Optimal Substructure Holds Here
> Any shortest prefix path inside `S` must stay optimal for `S \ {j}`, because replacing a longer prefix strictly lowers total tour cost while keeping the final edge `w(i, j)` fixed.
````
