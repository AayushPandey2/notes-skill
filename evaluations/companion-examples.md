---
title: Companion regression examples
type: evaluation-corpus
---

# Companion regression examples

These are author-created, narrowly scoped probes of the instructional contracts, not complete chapter bundles or independently generated model trials. Baseline evidence comes from the pre-change contracts in git, not invented historical outputs. No experimental measurements or live security outcomes are claimed. Plan fixtures accompany this corpus in `companion-cases.json`. The numerical checks and verbatim C/Python executions are in `run_regression.mjs`.

## Mathematics: quadratic method selection

Lab scope: solve a quadratic by recognizing structure, compare methods and verify roots. Intermediate; prerequisites are expansion, factoring and square roots. Given x²−5x+6=0, find both roots over the reals. A monic quadratic with small integer constant suggests searching for two integers whose sum is −5 and product is 6. They are −2 and −3, so (x−2)(x−3)=0. The zero-product rule gives x=2 or x=3. Alternatively, the discriminant is 25−24=1 and the quadratic formula gives (5±1)/2, again 2 and 3. Factoring is faster here; the formula generalizes when integer factors are unavailable. Substitution gives 4−10+6=0 and 9−15+6=0. Do not infer that every quadratic factors over the reals or drop the second root. Transfer: inspect discriminant and structure before choosing a method.

Assessment: for what real k does x²−kx+9=0 have exactly one distinct real root?

> [!success]- Answer
> A repeated real root occurs exactly when the discriminant is zero: k²−4(1)(9)=0. Thus k²=36 and k=6 or k=−6. For k=6 the polynomial is (x−3)²; for k=−6 it is (x+3)². Each has one distinct real root. The squared forms independently verify both parameter values. Keeping only k=6 incorrectly drops a valid negative parameter.

## Programming: C array maximum

Lab scope: scan a nonempty array without losing an all-negative maximum. Beginner; prerequisite syntax includes arrays, indexing, integer comparison, assignment, `for`, function parameters, `size_t`, pointers, `printf` and `main`. Here `const int *a` permits reading elements through a without modifying them; n is their count. The caller guarantees a non-null array with n>0. Initialize from a[0], then compare each remaining element. Initializing to zero is a logical bug for all-negative arrays. The complete driver deliberately exercises that boundary. In this driver, `sizeof a` gives the array's total size in bytes and `sizeof a[0]` gives one element's size, so their quotient is the element count. This works because a is an actual array in main; inside maximum, a is a pointer and sizeof would not recover its element count. `<stddef.h>` declares size_t and `<stdio.h>` declares printf.

```c
#include <stddef.h>
#include <stdio.h>

int maximum(const int *a, size_t n) {
    int best = a[0];
    for (size_t i = 1; i < n; ++i) {
        if (a[i] > best) {
            best = a[i];
        }
    }
    return best;
}

int main(void) {
    const int a[] = {-7, -2, -9};
    printf("%d\n", maximum(a, sizeof a / sizeof a[0]));
    return 0;
}
```

The array stays unchanged: best begins −7, becomes −2 at index 1, and remains −2 at index 2. Output is −2 followed by a newline. Time is O(n), auxiliary space O(1); the array is caller-owned. Sorting also finds a maximum but adds avoidable work for one query. Never call this contract with n=0: add a success/failure interface if empty input must be supported. To debug the zero-initialization variant, trace best on this negative fixture, identify the invalid initial candidate, restore a[0] and rerun.

Assessment: what does the function return on {4,4,1}, and why do ties preserve correctness?

> [!success]- Answer
> It initializes best=4. At index 1, 4>4 is false; at index 2, 1>4 is false. It returns 4. The invariant is that best equals the maximum of the processed prefix; an equal value does not change that maximum. The trace verifies the result. If the objective were an index of the last maximum, strict comparison would need reconsideration; that is a different output contract.

## Physics: vertical motion

Lab scope: select a kinematic law and cross-check by energy. Intermediate; constant acceleration, upward-positive axis and no air resistance. Given initial upward velocity u=10 m/s and g=10 m/s², find height above launch when v=0. Since time is absent, use v²=u²+2as with a=−g. Then 0=100−20h, hence h=5 m. Independently, ½mu²=mgh gives h=u²/(2g)=5 m; mass cancels. The units (m²/s²)/(m/s²) reduce to m. Doubling u quadruples h; u→0 gives h→0. Do not put +g into an upward-positive acceleration equation. These are idealized predictions, not measured heights.

Assessment: how long does ascent take under the same model?

> [!success]- Answer
> Given u=10 m/s, v=0 and a=−10 m/s², use v=u+at: 0=10−10t, so t=1 s. Verify by displacement: h=ut+½at²=10(1)−5(1)²=5 m, matching the independently obtained apex height. Constant gravity and negligible drag are validity conditions; the result is theoretical.

## ECE: loaded voltage divider

Lab scope: model loading using an equivalent circuit. Intermediate; prerequisites are Ohm's law and parallel resistance. An ideal 12 V source feeds R1=1 kΩ to node Vout; R2=2 kΩ and RL=2 kΩ each connect Vout to ground. The two lower resistors are parallel: Req=(2×2)/(2+2)=1 kΩ. Thus Vout=12×1/(1+1)=6 V. The source current is 12 V/2 kΩ=6 mA, and each lower branch carries 6 V/2 kΩ=3 mA. KCL verifies 6=3+3 mA. Unloaded output would be 8 V, so ignoring RL overestimates voltage. A lower divider resistance reduces loading sensitivity but increases dissipation; a buffer has different supply and headroom requirements. These are analytical nominal predictions with ideal components, not bench readings.

Assessment: check power conservation for this loaded circuit.

> [!success]- Answer
> Source power is 12 V×6 mA=72 mW. R1 dissipates (6 mA)²×1 kΩ=36 mW. R2 and RL each dissipate (6 V)²/2 kΩ=18 mW. The total 36+18+18=72 mW equals supplied power. Use ratings above worst-case dissipation with appropriate margin, rather than choosing a part exactly at its nominal calculated limit.

## ML: nearest-neighbor decision and tie

Lab scope: manually trace 1-nearest-neighbor classification and identify a tie boundary. Beginner; absolute distance and labeled examples. Training points are (0,A) and (4,B); query x=1 has distances 1 and 3 and predicts A. No optimizer, gradient, epochs or training-loss curve is relevant: fitting here stores examples. For x=2 the distances tie. A deterministic tie policy must be specified; this example chooses the first training point. A different ordering could change the tied result, which limits that policy. Compare manual arithmetic with this complete scratch implementation. The data are synthetic, not a measured benchmark.

For the implementation, `def nearest(query, samples):` defines a function with two input parameters; indentation groups its statements. A sample such as `(0, "A")` is a coordinate-label tuple, and square brackets collect tuples into a list. `sample[0]` reads the coordinate. `abs` computes absolute value. `lambda sample: ...` creates the one-argument distance function passed as the named `key` argument to `min`, which selects the sample having the smallest key. `point, label = ...` unpacks the selected pair; `return label` supplies the function result. `if not samples` detects an empty list, and `raise ValueError(...)` rejects that invalid input with an exception rather than returning a label. The `if __name__ == "__main__":` guard runs the indented driver when this file is executed directly; print writes each result followed by a newline.

```python
def nearest(query, samples):
    if not samples:
        raise ValueError("samples must be nonempty")
    point, label = min(samples, key=lambda sample: abs(query - sample[0]))
    return label

if __name__ == "__main__":
    samples = [(0, "A"), (4, "B")]
    print(nearest(1, samples))
    print(nearest(2, samples))
```

The function rejects an empty list before minimum selection. Each sample is a coordinate-label pair; the key function computes its distance and `min` keeps the first equal minimum. Scalar coordinates have no tensor dimension beyond one feature. Predicted stdout is A then A, each on a new line; the regression runner records actual execution. Time O(n), auxiliary space O(1). Changing only query position isolates the decision boundary; x=3 predicts B. A separate library is unnecessary for this miniature objective.

Assessment: does this classifier guarantee a reliable prediction far outside the training range?

> [!success]- Answer
> No. At x=100 it still chooses B because distances are 100 and 96, but nearest-neighbor selection supplies no evidence that the label mechanism remains valid outside the observed range. The computed label is B; reliability is a separate generalization claim. Obtain representative evaluation evidence and examine distribution shift rather than interpreting a deterministic result as confidence.

## Cybersecurity: defensive authorization model

Lab scope: analyze a synthetic local access decision, without contacting a system. Intermediate; prerequisites are authentication, authorization and resource ownership. Policy: an authenticated user may read only records they own. Given user U1 requesting record R2 owned by U2, checking authentication alone admits an unauthorized read. Setup a local truth table with authenticated=true and owner_match=false. Evaluate `authenticated AND owner_match`: false, hence deny. Correct the decision at the resource authorization boundary on every request, then verify authenticated-owner, authenticated-nonowner and unauthenticated cases. An administrative exception requires a separately defined privileged policy; do not add it implicitly. This is analytical policy review, not a tested deployment or claim of runtime security.

The local analytical decision table completes the policy check; authentication alone wrongly permits the third row. Ownership alone also cannot authenticate a requester.

| Authenticated | Owner matches | Permit |
|---|---|---|
| false | false | false |
| false | true | false |
| true | false | false |
| true | true | true |

These are Boolean evaluations, not requests sent to an endpoint. The regression evaluates the same four cases independently.

Assessment: why is hiding R2's identifier in the UI insufficient mitigation?

> [!success]- Answer
> The UI does not enforce the server's resource boundary. A client can submit a known or guessed identifier independently of visible controls. The server must authenticate the requester and authorize access to the particular record before releasing it. Verify with isolated tests for owner, nonowner and unauthenticated requests, including direct requests bypassing the UI. Random identifiers may reduce enumeration but cannot replace authorization. No actual endpoint was attacked or tested here.

## Humanities: philosophical argument analysis

No lab: the objective is evaluating a conceptual argument, with no requested construction or practical experiment. Keep argument analysis in the assessment companion. No code, apparatus or synthetic measurement is needed.

Assessment: “Every just rule treats like cases alike; this rule treats like cases alike; therefore this rule is just.” Is the inference valid?

> [!success]- Answer
> No. Let J mean “is just” and L mean “treats like cases alike.” The premises are J→L and L, which do not entail J; this affirms the consequent. A countermodel sets J false and L true: both premises remain true while the conclusion is false. Treating like cases alike is presented only as a necessary condition. An unjust rule could treat all comparable cases equally while imposing unjust treatment on all of them. A valid inference would need an additional sufficient-condition premise, defended substantively; merely reversing J→L is unjustified.
