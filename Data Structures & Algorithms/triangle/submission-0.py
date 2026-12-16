class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        rows = len(triangle)
        dp = [[0] * len(row) for row in triangle]
        
        # base case
        dp[0][0] = triangle[0][0]


        for r in range(1, len(triangle)):
            for c in range(len(triangle[r])):
                if c == 0:
                    dp[r][c] = triangle[r][c] + dp[r-1][c]

                elif r == c:
                    dp[r][c] = triangle[r][c] + dp[r-1][c-1]

                else:
                    dp[r][c] = triangle[r][c] + min(dp[r-1][c],dp[r-1][c-1])
        return min(dp[-1])