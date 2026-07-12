class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 1 2 3 4 5
        # 2 3 4 5 1
        # 3 4 5 1 2
        # 4 5 1 2 3
        # 5 1 2 3 4
        
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r) // 2

            if nums[m] < nums[r]:    # segment [m, r]
                r = m
            else:                    # segment [l, m]
                l = m + 1

        return nums[l]
