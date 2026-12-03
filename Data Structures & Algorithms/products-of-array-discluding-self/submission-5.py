class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        res = [0] * len(nums)

        mul = 1
        for i in range(1, len(nums), 1):
            mul *= nums[i - 1]
            prefix[i] = mul

        mul = 1
        for i in range(len(nums) - 2, -1, -1):
            mul *= nums[i + 1]
            suffix[i] = mul
        
        for i in range(len(nums)):
            res[i] = prefix[i] * suffix[i]

        return res


