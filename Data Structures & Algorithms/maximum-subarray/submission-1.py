class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [*nums]
        # dp stores max sum of the subarray that ends at index i

        for i in range(1, len(nums)):
            dp[i] = max(nums[i], nums[i] + dp[i-1])

        return max(dp)