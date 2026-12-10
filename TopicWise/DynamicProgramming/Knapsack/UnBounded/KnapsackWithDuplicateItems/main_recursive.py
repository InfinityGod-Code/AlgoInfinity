class Solution:
    def solution(self, values: list, weights: list, capacity: int) -> int:
        """Plain recursive unbounded knapsack without memoization."""
        if capacity <= 0:
            return 0

        best = 0
        for i in range(len(weights)):
            if 0 < weights[i] <= capacity:
                best = max(
                    best,
                    values[i] + self.solution(
                        values,
                        weights,
                        capacity - weights[i],
                    ),
                )

        return best

    def knapSack(self, val: list, wt: list, capacity: int) -> int:
        return self.solution(val, wt, capacity)


if __name__ == "__main__":
    examples = [
        ([1, 1], [2, 1], 3, 3),
        ([10, 30, 20], [5, 10, 15], 20, 60),
        ([], [], 10, 0),
    ]
    solution = Solution()
    failed = False

    for values, weights, capacity, expected in examples:
        actual = solution.solution(values, weights, capacity)
        status = "PASS" if actual == expected else "FAIL"
        print(
            f"{status}: values={values}, weights={weights}, "
            f"capacity={capacity}, expected={expected}, got={actual}"
        )
        failed |= actual != expected

    raise SystemExit(1 if failed else 0)
