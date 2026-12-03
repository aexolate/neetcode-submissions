class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        for n in nums:
            s.add(n)

        best_k = 0
        for n in nums:
            if n - 1 in s:
                continue

            ctr = n
            k = 1
            while True:
                if ctr + 1 in s:
                    k += 1
                    ctr += 1
                else:
                    break
            best_k = max(best_k, k)
        
        return best_k