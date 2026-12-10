class Solution:
    def solution(self, values: list, weights: list, capacity: int) -> int:
        """Bottom-up unbounded knapsack using a one-dimensional DP table."""
        if capacity <= 0:
            return 0

        dp = [0] * (capacity + 1)
        for current_capacity in range(1, capacity + 1):
            for i in range(len(weights)):
                if 0 < weights[i] <= current_capacity:
                    dp[current_capacity] = max(
                        dp[current_capacity],
                        values[i] + dp[current_capacity - weights[i]],
                    )

        return dp[capacity]

    def knapSack(self, val: list, wt: list, capacity: int) -> int:
        return self.solution(val, wt, capacity)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parent
    while not (root / "run_tests.py").exists() and root.parent != root:
        root = root.parent
    sys.path.insert(0, str(root))

    from run_tests import run_tests_for

    raise SystemExit(1 if run_tests_for(__file__)[1] else 0)
