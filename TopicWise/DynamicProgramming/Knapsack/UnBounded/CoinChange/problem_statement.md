## Coin Change

### Problem Statement

You are given an integer array `coins` representing coin denominations and an integer `amount` representing a total amount of money. Return the fewest number of coins needed to make up that amount.

You may use each denomination an unlimited number of times. If the amount cannot be made up by any combination of the coins, return `-1`.

### Examples

Example 1:
```
Input: coins = [1, 2, 5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1.
```

Example 2:
```
Input: coins = [2], amount = 3
Output: -1
Explanation: It is not possible to make amount 3 using only coins of value 2.
```

Example 3:
```
Input: coins = [1], amount = 0
Output: 0
Explanation: No coins are needed to make amount 0.
```

### Constraints

- ```1 <= coins.length <= 12```
- ```1 <= coins[i] <= 2^31 - 1```
- ```0 <= amount <= 10^4```
- Each coin denomination may be used an unlimited number of times.
