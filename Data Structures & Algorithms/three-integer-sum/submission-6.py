class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, v in enumerate(nums):
            if v > 0:
                break

            if i > 0 and v == nums[i - 1]:
                continue

            l = i + 1
            r = len(nums) - 1

            while l < r:
                sum = v + nums[l] + nums[r]
                if sum == 0:
                    res.append([v, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l-1] == nums[l]:
                        l += 1
                elif sum > 0:
                    r -= 1
                else:
                    l += 1

        return res
                
