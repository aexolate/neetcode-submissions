class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxHere = 0
        globalMax = nums[0];
        for n in nums:
            if maxHere < 0:
                maxHere = n
            else:
                maxHere = maxHere + n

            globalMax = max(maxHere, globalMax)

        return globalMax
        


