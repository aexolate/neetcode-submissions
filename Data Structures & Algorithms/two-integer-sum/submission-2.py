class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        
        seen = {}
        for i in range(len(nums)):
            remainder = target - nums[i]

            if remainder not in seen:
                seen[nums[i]] = i
            else:
                return [seen[remainder], i]
        
        return []