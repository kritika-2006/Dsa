class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for r1 in range(m):
            for c1 in range(n):
                if land[r1][c1] == 1:
                    # Find bottom-most row (r2) and right-most col (c2)
                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    ans.append([r1, c1, r2, c2])

                    # Mark all cells in this rectangular group as 0 (visited)
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0

        return ans