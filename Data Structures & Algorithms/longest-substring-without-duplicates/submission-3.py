class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mm = {}
        l = 0
        longest = 0

        for r in range(len(s)):
            if s[r] in mm:
                l = max(mm[s[r]] + 1, l)
            
            longest = max(longest, r - l + 1)
            mm[s[r]] = r

        return longest
