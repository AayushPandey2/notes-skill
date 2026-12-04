# Deep Learning Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md).

## Applicability & Shared Contract
Applies to neural networks, computational graphs, autograd, and deep architectures. Define I/O tensor shapes (`(B, d_in) -> (B, d_out)`), `dtype`, activation, loss scaling (e.g., logits-based cross-entropy), initialization, and optimizer once in the shared contract, defaulting to **Python** unless another stack is requested and **never including Rust unless explicitly requested**.

## Practical Realizations
1. **Manual Tensor Implementation:** Explicit NumPy forward pass, activation, loss scaling, manual chain-rule backprop, and parameter update on a tiny batch.
2. **Automatic Differentiation:** Minimal computational graph / tape / functional grad pass illustrating reverse-mode gradient accumulation and parameter/state complexity.
3. **Framework Implementation (Explicitly Select PyTorch OR JAX):** Use verified APIs for the chosen framework—never mix PyTorch stateful calls (`zero_grad()`, `.backward()`, `optimizer.step()`, `.train()`, `.eval()`) into JAX functional transforms (`jax.grad`, `value_and_grad`, explicit pytree parameters/optimizer state, stateless training flags).
4. **Testing, Training Diagnostics & Independent Exercises:** Gradient checks, debugging steps for initialization/normalization/clipping/`NaN`/overflow or shape/mode bugs, and coverage-driven **Independent Exercises** (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
Trace tensor shapes, intermediate forward/backprop states, edge cases, and failure modes. When a safe host runtime (`python3`, etc.) verifies standalone code in an isolated scratch directory, record `code_execution: verified_scratch` with exact output and toolchain; otherwise close code labs with **`Source and static review only; not compiled or executed here.`** (never claiming execution/benchmarking without observed or supplied evidence).

## Model-Specific Investigation Selection
Select architecture-native calculations, manual forward/backward traces, scratch and library implementations where useful. Explain tensor dimensions, unfamiliar operations, losses, optimizer behavior, training/inference differences, hyperparameter choice and intermediate outputs before interpreting them. Controlled comparisons hold splits/seeds/budget fixed, document failure cases and evaluation limitations, and finish with a reproducible conclusion and independent gradient/shape/baseline check. Do not force all model families through identical training or inference modules.
