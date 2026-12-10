class Solution:
    def solution(self, values: list, weights: list, capacity: int) -> int:
        """
        Memoized recursive solution for unbounded knapsack.
        Time  : O(n * capacity)
        Space : O(capacity)
        """
        return self.knapSack(values, weights, capacity)

    def knapSack(self, val: list, wt: list, capacity: int) -> int:
        
        memo = {}

        def solve(remaining_capacity: int) -> int:
            if remaining_capacity <= 0:
                return 0

            if remaining_capacity in memo:
                return memo[remaining_capacity]

            best = 0
            for i in range(len(wt)):
                if 0 < wt[i] <= remaining_capacity:
                    best = max(
                        best,
                        val[i] + solve(remaining_capacity - wt[i]),
                    )

            memo[remaining_capacity] = best
            return best

        return solve(capacity)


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