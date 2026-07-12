class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        for n in nums:
            s.add(n)

        max_len = 0
        for n in nums:
            next_num = n + 1
            seq_len = 1
            while next_num in s:
                seq_len += 1
                next_num += 1
            
            max_len = max(max_len, seq_len)
        
        return max_len
