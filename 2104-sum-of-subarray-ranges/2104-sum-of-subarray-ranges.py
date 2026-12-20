class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_mins() -> int:
            prev_less = [-1] * n
            next_less_eq = [n] * n
            stack = []

            for i in range(n):
                while stack and nums[stack[-1]] > nums[i]:
                    next_less_eq[stack.pop()] = i
                if stack:
                    prev_less[i] = stack[-1]
                stack.append(i)

            total = 0
            for i in range(n):
                left = i - prev_less[i]
                right = next_less_eq[i] - i
                total += nums[i] * left * right
            return total

        def sum_subarray_maxs() -> int:
            prev_greater = [-1] * n
            next_greater_eq = [n] * n
            stack = []

            for i in range(n):
                while stack and nums[stack[-1]] < nums[i]:
                    next_greater_eq[stack.pop()] = i
                if stack:
                    prev_greater[i] = stack[-1]
                stack.append(i)

            total = 0
            for i in range(n):
                left = i - prev_greater[i]
                right = next_greater_eq[i] - i
                total += nums[i] * left * right
            return total

        return sum_subarray_maxs() - sum_subarray_mins()