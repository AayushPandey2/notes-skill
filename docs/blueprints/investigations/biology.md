# Biology Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md), and enforces [physical-lab-safety.md](../../procedures/safety/physical-lab-safety.md).

## Applicability & Shared Biological System
Applies to molecular/cellular biology, genetics, physiology, evolution, and ecology. Define biological scale, entities, environmental conditions, and evidence provenance (Origin: **published**, **user-supplied**, **synthetic**, or **author-derived**; Method: **analytical**, **manual_arithmetic**, etc.) once. Never fabricate microscopy/assay observations, encourage unsupervised pathogen/agent handling, or force ML stacks.

## Practical Realizations
1. **Structure, Apparatus & Molecular/System Trace:** Pair anatomical/microscopy or apparatus setups with verified web-sourced raster visuals (`PNG`/`JPEG`/`WebP`), supplied raster figures, or concise native `mermaid` pathway diagrams per [representations.md](../../procedures/authoring/representations.md) (never standalone `.svg`, locally generated plots/PNGs, or AI image generators) and trace conformational binding, pathway steps, or regulatory feedback cleanly.
2. **Published Evidence & Observation Interpretation:** Analyze published curves, assays, or genetic/population datasets with structured observation-table columns (units, significant figures, calibration controls) without fabricating readings.
3. **Controlled Investigation Design:** Specify independent/dependent variables, controls, step-by-step safe measurement procedures, and theoretical vs. observed comparisons.
4. **Uncertainty, Variation & Model Breakdown:** Distinguish systematic vs. random error and biological variability, examine feedback disruption or steady-state assumptions, and include viva checks (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
Separate experimental mechanism from statistical correlation and distinguish illustrative sample values from supplied/published readings. If modeling code appears end with **`Source and static review only; not compiled or executed here.`** otherwise **`Biological mechanism and published/analytical evidence review only (no wet lab or code executed).`**

## Topic-Native Practical Coverage
Select mechanism tracing, genetics/probability problems, experimental design, data interpretation or safe published experimental analysis by objective. Teach question recognition, controls, method choice, justified interpretation and alternative explanations; include characteristic confounds and independent checks. No automatic apparatus, datasets or programming: conceptual-only topics without a meaningful practical objective omit the lab. Preserve safety and never invent biological observations.
