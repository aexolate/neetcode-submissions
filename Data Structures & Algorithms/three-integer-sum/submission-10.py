class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        # dont need to check last 2 remaining elements
        for i in range(0, len(nums) - 2, 1):
            l = i + 1
            r = len(nums) - 1

            if i > 0 and nums[i] == nums[i-1]:
                continue

            while l < r:
                tsum = nums[i] + nums[l] + nums[r]

                if tsum == 0:
                    res.append([nums[i],nums[l],nums[r]])

                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1

                    l += 1
                    r -= 1
                elif tsum > 0:
                    r -= 1
                else:
                    l += 1

        return res