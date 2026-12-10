# Coin Change (Minimum Coins)

## Core Idea

Each denomination can be used repeatedly. For each amount, try using each available coin and choose the option that results in the fewest coins.

The implementations are separated by approach:

- [main.py](main.py): top-down recursion with memoization
- [main_recursive.py](main_recursive.py): plain recursion without memoization
- [main_dp.py](main_dp.py): bottom-up dynamic programming

`main.py` remains memoized-recursive for every input. It temporarily raises Python's recursion limit when needed for large amounts and restores the original limit afterward.

## Recurrence

Let `dp[a]` be the minimum number of coins needed to form amount `a`:

```text
dp[0] = 0
dp[a] = min(dp[a - coin] + 1) for every coin <= a
```

An amount is unreachable when none of its coin choices leads to a reachable smaller amount. The implementation uses `amount + 1` as the unreachable sentinel and returns `-1` for an unreachable target.

## Diagram

![Coin Change decision tree](coin_change.png)

The diagram traces the remaining amount after choosing a coin. Negative remaining amounts are invalid; reaching zero completes a solution. The goal is to select the path with the fewest coins.

## Example

For `coins = [1, 2, 5]` and `amount = 11`, one optimal combination is `5 + 5 + 1`, which uses 3 coins.

## Edge Cases

- `amount == 0`: return `0`
- Negative amount: return `-1`
- No positive denomination: return `-1` for a positive amount
- Unreachable amount: return `-1`
- A coin larger than the amount: skip it

## Complexity

- Memoized recursion and bottom-up DP: time `O(amount * number_of_coins)`, space `O(amount)`
- Plain recursion: exponential time in the worst case and recursion-stack space proportional to the number of selected coins
