class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = [0] * len(height)
        suffix = [0] * len(height)

        max_val = 0
        for i in range(len(height)):
            prefix[i] = max_val
            max_val = max(max_val, height[i])

        max_val = 0
        for i in range(len(height) - 1, -1, -1):
            suffix[i] = max_val
            max_val = max(max_val, height[i])

        vol = 0
        for i in range(len(height)):
            v = min(prefix[i], suffix[i]) - height[i]
            if v > 0:
                vol += v
            

        return vol