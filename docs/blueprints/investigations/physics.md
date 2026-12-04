# Physics Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md), and enforces [physical-lab-safety.md](../../procedures/safety/physical-lab-safety.md).

## Applicability & Shared Physical Model
Applies to mechanics, thermodynamics, electromagnetism, waves/optics, and quantum mechanics. Define the system boundary, reference frame, coordinate axes, sign conventions, idealizations, apparatus descriptions (with verified web-sourced raster setup diagrams `PNG`/`JPEG`/`WebP` or supplied raster figures per [representations.md](../../procedures/authoring/representations.md) when helpful—never standalone `.svg`, locally generated plots/PNGs, or AI image generators), and SI units **once** in the shared contract—subsequent tracks reference this model rather than repeating identical derivations. Never invent wet-lab/apparatus readings or force ML/programming tracks.

## Practical Realizations
1. **Analytical Model:** Derive governing physical relationships and predicted behavior under stated idealizations.
2. **Safe Physical Investigation & Apparatus Procedure:** Safe educational apparatus, web-sourced setup figure, step-by-step measurement & calibration procedure, structured observation table columns (SI units + significant figures), and viva preparation cues (or published/simulated setup for hazardous regimes).
3. **Numerical Prediction & Parameter Sweep:** Vary one physical parameter while holding others fixed to predict behavior and limiting cases.
4. **Uncertainty, Error Sources & Idealization Breakdown:** Distinguish systematic vs. random error, propagate measurement uncertainty (checking SI unit cancellation), compare predictions against theoretical expectations, and analyze idealization limits (drag, finite amplitude, real-gas forces).

## Specialized Walkthrough & Verification
Report author-derived predictions using `analytical` or `manual_arithmetic` method and the verification status actually performed (simulation/measurement evidence must identify its actual authoring execution, supplied or published origin; never fabricate **observed** apparatus measurements). For non-code labs, end with **`Analytical, dimensional, and manual arithmetic review only (no physical apparatus or code executed).`**

## Activity and Numerical-Family Selection
Classify activities as numerical problems, physical experiments, derivations, graphical analysis or real-world applications; select only those serving this topic. Apparatus procedures and parameter sweeps above are optional, not universal obligations. For every major numerical family teach givens, unknowns, law selection, initial model, unit conversions and justified working through the final result. Compare useful approaches (e.g., energy versus force), perform dimensional and limiting-case checks, and identify sign/unit/idealization errors. For genuine physical experiments include aim, apparatus, labeled setup, governing principles, calibration, procedure, observation schema, calculations, results and precautions. Empty observation tables stay empty until actual evidence exists; calculated predictions are never measured readings. Graphical activities explain axes, slope/area and physical interpretation using permitted visuals or tables.
