class Solution:
    def solution(self, coins: list[int], amount: int) -> int:
        return self.coinChange(coins, amount)

    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount < 0:
            return -1
        if amount == 0:
            return 0

        usable_coins = [coin for coin in coins if coin > 0]
        if not usable_coins:
            return -1

        import sys

        memo = {}

        def solve(remaining: int) -> float:
            if remaining == 0:
                return 0
            if remaining in memo:
                return memo[remaining]

            best = float("inf")
            for coin in usable_coins:
                if coin <= remaining:
                    best = min(best, 1 + solve(remaining - coin))

            memo[remaining] = best
            return best

        original_recursion_limit = sys.getrecursionlimit()
        required_recursion_limit = amount // min(usable_coins) + 100
        if required_recursion_limit > original_recursion_limit:
            sys.setrecursionlimit(required_recursion_limit)

        try:
            answer = solve(amount)
        finally:
            if required_recursion_limit > original_recursion_limit:
                sys.setrecursionlimit(original_recursion_limit)

        return -1 if answer == float("inf") else int(answer)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parent
    while not (root / "run_tests.py").exists() and root.parent != root:
        root = root.parent
    sys.path.insert(0, str(root))

    from run_tests import run_tests_for

    raise SystemExit(1 if run_tests_for(__file__)[1] else 0)