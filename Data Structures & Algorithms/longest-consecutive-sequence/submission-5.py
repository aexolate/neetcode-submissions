class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best_k = 0

        for n in nums:
            if n - 1 in s:
                continue

            ctr = n
            k = 1
            while ctr + 1 in s:
                k += 1
                ctr += 1
                
            best_k = max(best_k, k)
        
        return best_k