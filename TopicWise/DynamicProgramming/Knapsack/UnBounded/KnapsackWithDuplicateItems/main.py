class Solution:
    def solution(self, values: list, weights: list, capacity: int) -> int:
        """
        MOST OPTIMIZED: Iterative bottom-up DP with space optimization.
        Uses a 1D DP array and iterates capacity forward (items may be reused).
        Time  : O(n * capacity)
        Space : O(capacity)
        """
        if capacity <= 0 or not values or len(values) != len(weights):
            return 0

        dp = [0] * (capacity + 1)

        for w in range(capacity + 1):
            for i in range(len(weights)):
                if weights[i] > 0 and weights[i] <= w:
                    dp[w] = max(dp[w], values[i] + dp[w - weights[i]])

        return dp[capacity]

    def knapSack(self, values: list, weights: list, capacity: int) -> int:
        """Compatibility wrapper for the original problem method name."""
        return self.solution(values, weights, capacity)


if __name__ == "__main__":
    # Bootstrap: add the repo root (where run_tests.py lives) to sys.path.
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parent
    while not (root / "run_tests.py").exists() and root.parent != root:
        root = root.parent
    sys.path.insert(0, str(root))

    from run_tests import run_tests_for

    raise SystemExit(1 if run_tests_for(__file__)[1] else 0)