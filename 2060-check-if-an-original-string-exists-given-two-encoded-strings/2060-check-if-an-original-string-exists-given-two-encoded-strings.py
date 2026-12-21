from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> consume 1..3 consecutive digits
            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit() and k - i < 3:
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
                return False

            # Case 2: s2[j] is a digit -> consume 1..3 consecutive digits
            if j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit() and k - j < 3:
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False

            # Case 3: Both are letters (or one reached end while diff != 0)
            if diff > 0:
                if j < n2:
                    return dfs(i, j + 1, diff - 1)
                return False

            if diff < 0:
                if i < n1:
                    return dfs(i + 1, j, diff + 1)
                return False

            # diff == 0: both must have matching letters
            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)