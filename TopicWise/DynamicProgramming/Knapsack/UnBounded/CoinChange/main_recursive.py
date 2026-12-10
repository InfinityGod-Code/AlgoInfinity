class Solution:
    def solution(self, coins: list[int], amount: int) -> int:
        """Plain recursive solution without memoization."""
        if amount < 0:
            return -1
        if amount == 0:
            return 0

        usable_coins = [coin for coin in coins if coin > 0]

        def solve(remaining: int) -> float:
            if remaining == 0:
                return 0
            if remaining < 0:
                return float("inf")

            best = float("inf")
            for coin in usable_coins:
                best = min(best, 1 + solve(remaining - coin))
            return best

        answer = solve(amount)
        return -1 if answer == float("inf") else int(answer)

    def coinChange(self, coins: list[int], amount: int) -> int:
        return self.solution(coins, amount)


if __name__ == "__main__":
    examples = [
        ([1, 2, 5], 6, 2),
        ([2], 3, -1),
        ([1], 0, 0),
        ([2, 3], 7, 3),
    ]
    solution = Solution()
    failed = False

    for coins, amount, expected in examples:
        actual = solution.solution(coins, amount)
        status = "PASS" if actual == expected else "FAIL"
        print(
            f"{status}: coins={coins}, amount={amount}, "
            f"expected={expected}, got={actual}"
        )
        failed |= actual != expected

    raise SystemExit(1 if failed else 0)
