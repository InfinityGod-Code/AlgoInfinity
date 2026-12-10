class Solution:
    def solution(self, coins: list[int], amount: int) -> int:
        """Bottom-up dynamic programming for the minimum number of coins."""
        if amount < 0:
            return -1
        if amount == 0:
            return 0

        usable_coins = [coin for coin in coins if coin > 0]
        if not usable_coins:
            return -1

        unreachable = amount + 1
        dp = [0] + [unreachable] * amount

        for subtotal in range(1, amount + 1):
            for coin in usable_coins:
                if coin <= subtotal:
                    dp[subtotal] = min(dp[subtotal], 1 + dp[subtotal - coin])

        return -1 if dp[amount] == unreachable else dp[amount]

    def coinChange(self, coins: list[int], amount: int) -> int:
        return self.solution(coins, amount)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parent
    while not (root / "run_tests.py").exists() and root.parent != root:
        root = root.parent
    sys.path.insert(0, str(root))

    from run_tests import run_tests_for

    raise SystemExit(1 if run_tests_for(__file__)[1] else 0)
