# Subject Theory Blueprint: Electrical & Electronics Engineering

## Purpose

Give Electrical and Electronics Engineering notes rigorous physical, mathematical, and circuit-level teaching structure aligned with [physical-lab-safety.md](../../procedures/safety/physical-lab-safety.md).

## 1. Core Engineering Progression & Method Selection

Develop topics naturally along:
**Physical phenomenon $\to$ component model & sign convention $\to$ circuit/system configuration $\to$ analysis-method selection $\to$ governing equations $\to$ analytical/transient/frequency solution $\to$ signal behavior $\to$ non-ideal effects & tolerances $\to$ engineering application & limits.**

Always establish **reference directions** and the **passive sign convention** before writing element equations ($v = iR$, $p = vi$, $i = C\frac{dv}{dt}$, $v = L\frac{di}{dt}$). Qualify **Kirchhoff's Voltage Law (KVL)** explicitly under **lumped-circuit assumptions** (negligible time-varying magnetic flux linkage outside lumped inductors; distinguish loop KVL from induced electromotive force $\oint \mathbf{E}\cdot d\mathbf{l} = -\frac{d\Phi_B}{dt}$). Teach *why* a circuit reduction (series/parallel, Thévenin/Norton) or analysis method (nodal vs. mesh vs. superposition vs. phasors/Laplace) fits the topology.

## 2. Subdomain Theory Obligations

- **Circuit theory:** Nodes, branches, loops, KCL, lumped-circuit KVL, Thévenin/Norton equivalents, nodal/mesh analysis, superposition (linearity limits), maximum power transfer.
- **Analog electronics:** Biasing & DC operating point (Q-point), small-signal linearization, gain, input/output impedance & loading, frequency response & saturation clipping.
- **Digital electronics:** Number systems, Boolean algebra & minimization, combinational vs. sequential logic, flip-flops, setup/hold timing, hazards/glitches, finite-state machines.
- **Semiconductor devices:** Charge carriers, $p$-$n$ junctions, depletion region, diode/BJT/MOSFET operating regions (cutoff, triode/linear, saturation), ideal vs. non-ideal $I$–$V$ behavior.
- **Signals & systems:** Continuous vs. discrete time, LTI properties (linearity, time-invariance, causality, BIBO stability), convolution, Fourier/Laplace/z-transforms, sampling & aliasing.
- **Control systems:** Open- vs. closed-loop feedback, transfer functions, poles/zeros, transient vs. steady-state response, stability margins & trade-offs.
- **Embedded systems:** Memory-mapped registers, GPIO, timers/PWM, ADC/DAC, interrupts vs. polling, `volatile`/concurrency hazards, peripheral buses (SPI/I2C/UART).
- **Electrical machines & Power systems:** Electromagnetic induction, Faraday/Lorentz laws, torque/speed curves, efficiency/losses, three-phase phasors, generation/transmission, protection & safety boundaries.

## 3. Representations and application

For circuit analysis, use an accurate eligible circuit schematic when topology is part of the task. Identify terminals, current directions and reference polarities on the same representation used in the equations. Check the solution against the circuit laws or a second analysis. For digital logic, choose among expressions, truth tables, state graphs and timing diagrams, and verify agreement wherever two describe the same signal. For communications and signals, connect the waveform's time-domain features to the relevant frequency-domain features, with axis units and assumptions. Use Mermaid for signal flow or state relationships when suitable.

## 4. Intuition, Web-Sourced Schematics & Worked Practice
Ground each electrical model in physical/signal intuition and design trade-offs before equations (closing phasors, complex impedance, or ODE prerequisites inline). Before using a frequency-domain gain such as $-Z_f/Z_{in}$, define both impedances and their circuit locations, introduce the complex-frequency notation and steady-state assumptions actually used, and derive any needed parallel impedance from branch-current addition. A previously derived resistor gain does not by itself teach the impedance generalization. Alternatively use a fully explained time-domain component-law derivation when that better fits the learner. Pair circuit topologies, waveforms, $I$–$V$ characteristics, and frequency responses with verified web-sourced raster schematics/diagrams (`PNG`/`JPEG`/`WebP`), supplied raster figures, or concise `mermaid` signal-flow diagrams per [representations.md](../../procedures/authoring/representations.md) (never standalone `.svg`, locally generated plots/PNGs, AI image generators, or ASCII graphs), and follow one sign-checked worked calculation with an independent analysis or fault check.

## 5. ECE Architectural Summary (Skills, Misconceptions & Quality Bar)
- **Preferred progression:** Physical/component behavior $\to$ passive sign convention & terminal polarities $\to$ circuit/topology & analysis-method selection (nodal, mesh, Thévenin, superposition, phasor/Laplace) $\to$ operating-regime verification (e.g., op-amp negative-feedback virtual short vs. positive-feedback/open-loop saturation, cutoff/triode/saturation) $\to$ waveforms/frequency response $\to$ non-ideal limits (rail clipping, input bias/offset, slew rate, gain-bandwidth product, loading) & fault checks.
- **Essential practical skills & representations:** Label currents/voltages consistently on schematics, select the lowest-friction analysis method, verify linear/small-signal/feedback assumptions before using shortcut formulas, and read time-domain waveforms alongside Bode/transfer curves.
- **Characteristic misconceptions:** Applying virtual-short ($v_+ \approx v_-$) to open-loop or positive-feedback comparators; ignoring supply-rail saturation; conflating KVL under lumped assumptions with induced-EMF loops; ignoring source/load impedance loading; mistaking power absorbed vs. delivered signs.
- **Subject quality criteria:** Explicit passive sign convention, verified operating-regime assumptions, units and tolerances, and independent law/second-method cross-checks.
