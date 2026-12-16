class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            l_len = left[i - 1] if i > 0 else 0
            r_len = right[i + 1] if i + 1 < n else 0

            # Extend left or right by 1 via replacing nums[i]
            ans = max(ans, l_len + 1, r_len + 1)

            # Merge left and right if nums[i-1] <= nums[i+1]
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, l_len + 1 + r_len)

        return ans