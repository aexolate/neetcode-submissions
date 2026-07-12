class Solution:
    def climbStairs(self, n: int) -> int:

        # 1, 2, 3

        prev2 = 1
        prev1 = 2
        step = 2

        if n == 1:
            return 1
        if n == 2:
            return 2

        while step < n:
            step += 1
            next = prev1 + prev2

            prev2 = prev1
            prev1 = next

        return prev1

