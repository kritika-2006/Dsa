class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        LIMIT = 10**5

        # Case 1: Pick 2 elements from nums and replace a 3rd element with +10^5 or -10^5
        best_pair_abs = max(
            abs(nums[-1] * nums[-2]),
            abs(nums[0] * nums[1]),
            abs(nums[-1] * nums[0]),
        )
        ans = best_pair_abs * LIMIT

        # Case 2: If n >= 4, we can replace an unused 4th element and pick 3 original elements
        if len(nums) >= 4:
            ans = max(
                ans,
                nums[-1] * nums[-2] * nums[-3],
                nums[0] * nums[1] * nums[-1],
            )

        return ans

    # Aliases for platform method name compatibility
    maximumProduct = maxProduct
    solve = maxProduct