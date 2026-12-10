## Knapsack with Duplicate Items

### Problem Statement

Given weights and values of `n` items and a knapsack capacity `W`, find the maximum value that can be obtained. Each item can be selected any number of times.

### Examples

Example 1:
```
Input: val[] = [1, 1], wt[] = [2, 1], W = 3
Output: 3
Explanation: Pick the item with weight 1 three times for total value 3.
```

Example 2:
```
Input: val[] = [10, 30, 20], wt[] = [5, 10, 15], W = 100
Output: 300
Explanation: Pick the item with weight 10 ten times for total value 300.
```

Example 3:
```
Input: val[] = [60, 100, 120], wt[] = [10, 20, 30], W = 50
Output: 300
Explanation: Pick the item with weight 10 five times, or use available combinations to obtain the maximum value 300.
```

### Constraints

- ```1 <= n <= 100``` (number of items)
- ```1 <= W <= 1000``` (knapsack capacity)
- ```1 <= val[i], wt[i] <= 100``` (item values and weights)
- An item may be used multiple times