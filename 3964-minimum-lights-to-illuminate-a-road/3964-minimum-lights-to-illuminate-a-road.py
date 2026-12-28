class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        lit = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            if cur > 0:
                lit[i] = True

        ans = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
                continue
            ans += 1
            # Place additional bulb at min(n - 1, i + 1), covering up to i + 2
            i = min(n, i + 3)

        return ans