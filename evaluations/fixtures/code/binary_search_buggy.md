# Source Snippet: Binary Search Implementation

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return -1
```
Analyze half-open interval invariants `[lo, hi)`, termination, and overflow behavior in fixed-width integer languages.
