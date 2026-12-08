# Mathematics Inclusion and Presentation Gates

**When to load:** Load when a note contains equations, derivations, proofs, numerical traces, units, or quantitative bounds.

## Instructions

### Inclusion Profiles and Ordering

Match math depth to the learning objective without forcing equations onto conceptual topics:

| Profile | Treatment |
|---|---|
| `Conceptual` | Words, examples, and visuals without formulas |
| `Quantitative intuition` | Counts, ratios, units, and small numerical checks |
| `Working formulation` | Main equations, symbol meanings, and worked examples |
| `Derivation and mechanism` | Justified intermediate steps, assumptions, and limits |
| `Formal reasoning` | Definitions, quantifiers, proofs, and counterexamples |

Climb the concrete-to-abstract ladder before introducing general notation. Give a plain-language goal, a small example, and operator meanings first. Never stack more than two consecutive display equations without an intervening numerical check.

Define every symbol, unit, sign convention, and domain constraint before first use. Never preview derived symbols or equations inside early intuition blocks or prerequisites before defining them. Extract every symbol—including subscripted widths, derived constants, and companion variables—across the main note and companions into `## Notation Reference` without overloading letters across domains. Show the explicit differentiated or substituted expression in every verification check, including radical forms.

Derive composite shortcuts from basic laws before using them. Show every non-trivial rearrangement, log or exponent identity, sign cancellation, and calculus step as explicit vertical `aligned` lines. Show a 2-to-3-line derivation for every numerical-stability identity used in code. Never jump from setup straight to the final expression, and keep objective proofs visible.

### Boxed Single-Line Display Math

Put opening and closing `$$` delimiters on separate lines. Place strictly **one equation** inside each `$$ ... $$` block, or one step per `\\` row inside `aligned`. Never pack two formulas on one line separated by `,`, `;`, or `\qquad`.

Wrap every standalone display formula in `\boxed{...}` on its own `$$` block. In multi-step `aligned` derivations, wrap the complete final RHS result in `\boxed{...}`—never box only one addend or factor. Keep `=`, `\approx`, and inequality operators outside the box, and NEVER place `&` alignment tabs or `\\` breaks inside `\boxed{...}`.

Keep each `aligned` row under 50 rendered characters in prose and under 42 characters inside callouts. Place at most two small matrices on one row. Use `\frac` instead of `\tfrac` inside display blocks.

Inside Markdown tables, avoid raw pipes by writing `\lvert x \rvert`, `\lVert x \rVert`, `\mid`, and `\det(A)`. Do not use `\color` or `==highlight==` inside math.

### Consistency, Coverage, and Verification

Lock every named sign, unit, operation label (such as MACs versus FLOPs), coordinate, or counting convention across prose, tables, code, and companions. Never mix payload-only comparisons with container-access probes across files. Verify paired vector and polarity directions independently in sign arguments. Add a 2-line warning if competing textbook conventions exist.

Keep full intermediate precision and mark rounded displays with `\approx`. Match final significant figures to displayed constants or state internal precision. State the exact baseline for relative gains or losses rather than absolute efficiency fractions.

Verify every asymptotic term (*linear*, *quadratic*, *exponential*) and $O(\cdot)$ scaling claim mathematically across scales. Distinguish constant-factor widening from slower asymptotic decay. Check integrand limits before calling any finite-interval integral improper or conditional. Verify exact objective scaling (such as summed versus averaged loss) before stating any library parameter equivalence.

When teaching multi-sample averaging, regularization, or multi-parameter updates, include a concrete multi-sample ($n > 1$) worked example.

If Python runs safely, verify every literal printed number, inline arithmetic difference, rate or scale multiplier ratio, binary/decimal unit divisor (`1024` versus `1000`), bound, and intermediate derivation step at asymmetric inputs. Test iterative bound solvers against closed-form formulas at boundary thresholds, and test sensitivity formulas at `<= 5%` perturbations. Otherwise note static review only in chat.

## Examples

### Boxed Standalone Formula and Vertical Derivation

```markdown
$$
\boxed{z = \mathbf{w}^\top \mathbf{x} + b}
$$

$$
\begin{aligned}
v^2 &= u^2 + 2as \\
0 &= 10^2 + 2(-10)h \\
20h &= 100 \\
\boxed{h = 5\text{ m}}
\end{aligned}
$$
```

### Table-Safe Math Notation

```markdown
| Quantity | Expression | Condition |
|---|---|---|
| Norm | $\lVert \mathbf{w} \rVert_2$ | Real vector |
| Conditional | $P(A \mid B)$ | $P(B) > 0$ |
```
