class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_here = 0
        global_max = nums[0]

        for n in nums:
            if max_here < 0:
                max_here = n
            else:
                max_here += n
            global_max = max(global_max, max_here)

        return global_max