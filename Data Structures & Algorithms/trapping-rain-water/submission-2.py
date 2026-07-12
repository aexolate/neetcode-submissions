class Solution:
    def trap(self, height: List[int]) -> int:

        l = 0
        r = len(height) - 1
        l_max, r_max = 0, 0
        vol = 0

        while l < r:
            l_max = max(height[l], l_max)
            r_max = max(height[r], r_max)
            
            if l_max < r_max:
                vol += min(l_max, r_max) - height[l]
                l += 1
            else:
                vol += min(l_max, r_max) - height[r]
                r -= 1

        return vol

        ## Prefix/Suffix Solution
        # prefix = [0] * len(height)
        # suffix = [0] * len(height)

        # max_val = 0
        # for i in range(len(height)):
        #     prefix[i] = max_val
        #     max_val = max(max_val, height[i])

        # max_val = 0
        # for i in range(len(height) - 1, -1, -1):
        #     suffix[i] = max_val
        #     max_val = max(max_val, height[i])

        # vol = 0
        # for i in range(len(height)):
        #     v = min(prefix[i], suffix[i]) - height[i]
        #     if v > 0:
        #         vol += v
            
        # return vol