class Solution:
    def trap(self, height: List[int]) -> int:
        #prefix/suffix sol - TO TRY OTHER METHODS

        prefix = [0] * len(height)
        suffix = [0] * len(height)
        res = 0

        max_h = 0
        for i in range(len(height)):
            max_h = max(max_h, height[i])
            prefix[i] = max_h

        max_h = 0
        for i in range(len(height) - 1, 0, -1):
            max_h = max(max_h, height[i])
            suffix[i] = max_h

        for i in range(len(height)):
            if(min(suffix[i], prefix[i]) - height[i]) > 0:
                res += min(suffix[i], prefix[i]) - height[i]

        return res