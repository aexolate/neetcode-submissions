class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        res = []
        # -4, -1, -1, 0, 1, 2

        # dont need to check last 2 remaining elements
        for i in range(0, len(nums) - 2, 1):
            l = i + 1
            r = len(nums) - 1

            while l < r:
                tsum = nums[i] + nums[l] + nums[r]

                if tsum == 0:
                    if ([nums[i],nums[l],nums[r]] not in res):
                        res.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r -= 1
                elif tsum > 0:
                    r -= 1
                else:
                    l += 1

        return res