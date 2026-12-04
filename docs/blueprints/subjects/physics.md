# Subject Theory Blueprint: Physics

## Purpose

Teach Physics through **physical systems, reference frames, conservation laws, ideal-to-real model progression, limiting-case checks, and measurement uncertainty** aligned with [physical-lab-safety.md](../../procedures/safety/physical-lab-safety.md).

## Select the teaching mode

- **Conceptual:** Begin with the phenomenon and a prediction. Use a visual or a carefully chosen contrast to connect observable behavior to the governing relationship and interpret its limits.
- **Numerical:** Identify knowns, unknowns, system boundary and directions. Choose the law by its conditions, carry units and signs through the solution, and interpret direction and magnitude. Include a practice case that changes which law or setup the learner needs. When the objective includes setting up an integral or summing contributions, show how to express any changing geometry or cancelling components used in the calculation. A special case with all contributions identical cannot teach that setup by itself. For symmetry-based methods, identify which symmetry belongs to the source, which geometry is chosen for the calculation, and which components survive. Compare a changed source or orientation where the method still holds but the simplification fails.
- **Experimental:** Organize around the aim, apparatus, measurement principle, justified procedure, observation record, calculation and uncertainty. Distinguish anticipated results from measured results. Include a check of a precaution or source of error when relevant.

## 1. Core Theory Obligations

1. **System Boundary & Conventions:** Define the system of interest, surroundings, coordinate axes, reference frame (inertial vs. non-inertial), and sign conventions before writing equations.
2. **Governing Laws vs. Equations of State & Constitutive Relations:** Distinguish fundamental laws (conservation of energy/momentum/charge, Newton's laws, Maxwell's equations, thermodynamic laws) from empirical constitutive relations (Hooke's law, Ohm's law) and **idealized equations of state** (such as the ideal gas law $PV=nRT$, distinguishing ideal point-particle/no-interaction assumptions from real-gas behavior).
3. **Ideal-to-Real Progression:** Explicitly state simplifying idealizations (point mass, frictionless surface, small angle, ideal gas), then show how relaxing them (drag, non-inertial terms, van der Waals interactions) changes the model and introduces new regimes.
4. **Dimensional, Limiting & Qualitative Checks:** Check SI units at every stage, distinguish scalars vs. vectors and state functions vs. path quantities (heat vs. temperature, work, mass vs. weight, velocity vs. acceleration, energy vs. power), and test extreme limits ($m \to 0$, $v \ll c$, $\theta \to 0$).
5. **Experimental Honesty:** Separate theoretical predictions from measured data and uncertainty propagation; never invent physical apparatus observations.

## 2. Phenomenon-Specific Branches (Activate Matching Branch)

- *Mechanics:* Free-body diagrams, reference frames, work-energy vs. impulse-momentum, rotational dynamics.
- *Thermodynamics:* System/control-volume boundary, state vs. process variables, First/Second Laws, entropy & irreversibility.
- *Electromagnetism:* Charge/current sources, fields vs. potentials, Gauss/Faraday/Ampère-Maxwell laws, boundary conditions. For magnetostatics, distinguish the field contribution of one finite segment from the total field of a complete steady-current circuit. A straight axial segment alone still has an azimuthal field constant on a coaxial circle; finite length alone does not establish loss of that rotational symmetry. Apply Ampère circulation to a current-continuous source including its return path, then test the symmetry of that complete source. Do not apply the infinite-wire result to the isolated segment or infer that a locally small return-path field is negligible everywhere on the contour. Verify the distinction against [Oregon State’s finite-segment construction](https://books.physics.oregonstate.edu/GSF/wire.html) and [MIT’s integral-law conditions](https://web.mit.edu/6.013_book/www/chapter1/1.4.html).
- *Waves & Optics:* Wave equation, superposition/interference, boundary reflection/refraction, diffraction limits.
- *Quantum Mechanics:* State vectors/wavefunctions, operators/observables, measurement probabilities, commutation & uncertainty.

## 3. Physical Intuition, Web-Sourced Visuals & Practice
Develop physical intuition from an observable everyday phenomenon and close prerequisite vector/calculus tools inline before writing formal governing equations. If a derivation changes variables or verifies an antiderivative, demonstrate the particular differentiation/integration rules it uses before that transition (for example, a scalar product/chain-rule calculation and the derivative of the chosen trigonometric parameterization). Naming a rule or listing calculus as an uncertain prerequisite is not a local bridge; teach only the operations needed for the scoped derivation. Distribute verified web-sourced raster diagrams (`PNG`/`JPEG`/`WebP`), supplied raster figures, or concise native `mermaid` process diagrams of physical systems, forces, fields, apparatus, or experimental spectra per [representations.md](../../procedures/authoring/representations.md) (with 3-way non-redundant context/caption/interpretation; never standalone `.svg`, locally generated plots/PNGs, AI image generators, or ASCII graphs), and progress from one unit-checked symbolic-and-limiting-case worked example to an independent prediction/problem check.

## 4. Physics Architectural Summary (Skills, Misconceptions & Quality Bar)
- **Preferred progression:** Phenomenon $\to$ system boundary & reference frame $\to$ governing physical laws & units $\to$ derivations & ideal-to-real assumptions $\to$ method selection (e.g., Biot–Savart integration vs. Ampère symmetry, energy vs. kinematics) $\to$ unit-checked numericals & limiting cases.
- **Essential practical skills & representations:** Set up free-body/geometry/coordinate diagrams, choose applicable laws by symmetry/preconditions, track SI units and vector directions, propagate uncertainty in experiments, and verify extreme limits.
- **Characteristic misconceptions:** Force required to sustain constant velocity; field vs. force; mass vs. weight; heat vs. temperature; applying high-symmetry shortcuts (Gauss/Ampère) when symmetry is broken; dropping vector directions when integrating $d\mathbf{B}$ or $d\mathbf{E}$.
- **Subject quality criteria:** Complete system boundaries and sign conventions, exact units on every numerical step, clear experimental-vs.-theoretical separation, and verified limiting cases.
