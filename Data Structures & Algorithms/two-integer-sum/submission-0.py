class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            n = nums[i]
            compl = target - n
            if compl in seen:
                return [seen[compl], i]
            else:
                seen[n] = i