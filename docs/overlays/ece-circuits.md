# ECE and Circuits Overlay

**When to load:** Load only for electrical engineering, analog/digital circuits, signals, or power topics.

## Instructions

Establish reference polarities and the passive sign convention ($p = vi$ absorbed when current enters `+`) before writing element equations. Qualify Kirchhoff's Voltage Law under lumped-circuit assumptions, distinguishing loop KVL from induced EMF. Verify op-amp operating regimes before writing gain equations. Apply virtual short ($v_+ \approx v_-$) only under negative feedback inside supply rails. Use saturation limits for open-loop or positive-feedback comparators. Check results with KCL, power balance, or a second analysis method.

## Examples

```markdown
For a loaded divider ($V_{\text{in}} = 12\text{ V}$, $R_1 = 1\text{ k}\Omega$, $R_2 = R_L = 2\text{ k}\Omega$), compute $R_{\text{eq}} = 1\text{ k}\Omega$, giving $V_{\text{out}} = 6\text{ V}$ and $I = 6\text{ mA}$.

Check power balance: supplied $P_{\text{in}} = 12 \times 6 = 72\text{ mW}$ equals dissipated $36 + 18 + 18 = 72\text{ mW}$.
```
