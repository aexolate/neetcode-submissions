class Solution:
    def rob(self, nums: List[int]) -> int:
        # 2 9 8 3 6

        # 2 2 10 10 16
        # 0 9 9 12 12

        # upto previous, current
        rob1, rob2 = 0, 0

        for n in nums:
            tmp = max(n + rob1, rob2)
            rob1 = rob2
            rob2 = tmp

        return rob2

