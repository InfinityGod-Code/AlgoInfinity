# Knapsack with Duplicate Items (Unbounded Knapsack)

## Core Idea

This is an unbounded knapsack problem: each item can be chosen multiple times. There is no item-index limit, only a capacity limit.

The three implementations are kept separately:

- [main.py](main.py): top-down recursion with memoization
- [main_recursive.py](main_recursive.py): plain recursion without memoization
- [main_dp.py](main_dp.py): bottom-up dynamic programming

`main.py` switches to bottom-up iteration when the estimated recursive depth approaches Python's recursion limit, so maximum-capacity inputs remain supported.

For a capacity `W`, the maximum value is:

```text
dp[W] = max(dp[W], val[i] + dp[W - wt[i]])
```

where `wt[i] <= W`.

## Recurrence

```text
dp[0] = 0

For every capacity w from 0 to W:
    For every item i:
        if wt[i] <= w:
            dp[w] = max(dp[w], val[i] + dp[w - wt[i]])
```

The capacity loop uses the forward direction so a newly updated smaller capacity can contribute again to a larger capacity. This is what permits duplicate item selection.

## Diagram

![Unbounded knapsack recursion tree](diagrams/unbounded.png)

The diagram shows the decision tree for capacity `W = 3`, where the same item can appear again in a lower-capacity subproblem. Memoization or dynamic programming avoids recomputing repeated states.

## Example

For `values = [1, 1]`, `weights = [2, 1]`, and `capacity = 3`:

- Using the weight-1 item once: value `1`
- Using it twice: value `2`
- Using it three times: value `3`
- The weight-2 item is not better

Therefore, the answer is `3`.

## Edge Cases

- `capacity == 0`: the answer is `0`
- No items: the answer is `0`
- An item is heavier than the capacity: it cannot contribute
- Repeated selection is allowed
- A mismatched values/weights list: return `0`

## Complexity

- Memoized recursion and bottom-up DP: time `O(n * W)`, space `O(W)`
- Plain recursion: exponential time in the capacity in the worst case, with recursion-stack space proportional to the number of selected items

## 0/1 vs Unbounded

| Property | 0/1 Knapsack | Unbounded Knapsack |
|---|---|---|
| Item usage | At most once | Unlimited |
| 1D capacity loop | Backward | Forward |
| Typical recurrence | `dp[w] = max(dp[w], val[i] + dp[w-wt[i]])` | `dp[w] = max(dp[w], val[i] + dp[w-wt[i]])` |
