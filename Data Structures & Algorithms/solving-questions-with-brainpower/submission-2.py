import sys

class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 100))
        dp = [-1] * n

        def dfs(index: int) -> int:
            if index >= n:
                return 0
            if dp[index] != -1:
                return dp[index]

            points, brainpower = questions[index]
            dp[index] = max(
                dfs(index + 1),
                points + dfs(index + brainpower + 1),
            )
            return dp[index]

        return dfs(0)