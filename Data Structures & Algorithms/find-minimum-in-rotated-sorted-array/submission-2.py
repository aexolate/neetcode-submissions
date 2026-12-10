class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [R][L]
        #               m>l r>l m>r
        # [1,2,3,4]     T   T   F
        # [2,3,4|1]     T   F   T
        # [3,4|1,2]     F   F   F
        # [4|1,2,3]     F   F   F
        # [L][R]


        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r) // 2

            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m

        return nums[l]

            
