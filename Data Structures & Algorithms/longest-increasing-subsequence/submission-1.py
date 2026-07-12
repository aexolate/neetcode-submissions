class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = []
        dp.append(nums[0])

        LIS = 1

        for i in range(1, len(nums)):
            # nums[i] is increasing
            if dp[-1] < nums[i]:
                dp.append(nums[i])
                LIS += 1
                continue

            l,h = 0, len(dp)
            while l < h:
                m = (l + h) // 2
                if dp[m] < nums[i]:
                    l = m + 1
                else:
                    h = m
            dp[l] = nums[i]

        return LIS
