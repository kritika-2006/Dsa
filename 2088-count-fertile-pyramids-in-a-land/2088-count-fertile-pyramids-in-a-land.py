class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        # 1. Normal pyramids (apex at top: row r, expanding downwards to r + 1)
        dp = [row[:] for row in grid]
        for r in range(m - 2, -1, -1):
            for c in range(n):
                if dp[r][c] == 1:
                    left = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                    mid = dp[r + 1][c]
                    right = dp[r + 1][c + 1] if c + 1 < n else 0
                    dp[r][c] = 1 + min(left, mid, right)
                    if dp[r][c] > 1:
                        ans += dp[r][c] - 1

        # 2. Inverse pyramids (apex at bottom: row r, expanding upwards to r - 1)
        inv_dp = [row[:] for row in grid]
        for r in range(1, m):
            for c in range(n):
                if inv_dp[r][c] == 1:
                    left = inv_dp[r - 1][c - 1] if c - 1 >= 0 else 0
                    mid = inv_dp[r - 1][c]
                    right = inv_dp[r - 1][c + 1] if c + 1 < n else 0
                    inv_dp[r][c] = 1 + min(left, mid, right)
                    if inv_dp[r][c] > 1:
                        ans += inv_dp[r][c] - 1

        return ans