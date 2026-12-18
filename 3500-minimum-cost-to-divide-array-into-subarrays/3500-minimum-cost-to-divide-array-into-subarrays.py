from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)

    # 1-based prefix sums
    p_num = [0] * (n + 1)
    p_cost = [0] * (n + 1)
    for i in range(n):
      p_num[i + 1] = p_num[i] + nums[i]
      p_cost[i + 1] = p_cost[i] + cost[i]

    total_cost = p_cost[n]
    dp = [float('inf')] * (n + 1)
    dp[0] = 0

    for r in range(1, n + 1):
      for l in range(r):
        subarray_cost = p_num[r] * (p_cost[r] - p_cost[l])
        k_contribution = k * (total_cost - p_cost[l])
        dp[r] = min(dp[r], dp[l] + subarray_cost + k_contribution)

    return dp[n]