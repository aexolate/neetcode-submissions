class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mapping = {}
        l = 0
        best = 0
        max_count = 0

        for r in range(len(s)):
            c = s[r]
            mapping[c] = mapping.get(c, 0) + 1

            max_count = max(max_count, mapping[c])

            if ((r - l + 1) - max_count > k):
                mapping[s[l]] -= 1
                l += 1
            else:
                best = max(best, r - l + 1)

        return best

            

        
