class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        postfix = [1] * len(nums)

        total = 1
        for i in range(len(nums)):
            prefix[i] = total
            total *= nums[i]

        total = 1
        for i in range(len(nums) - 1, -1, -1):
            print(i)
            postfix[i] = total
            total *= nums[i]

        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = prefix[i] * postfix[i]

        return res