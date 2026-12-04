class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mapping = {}

        l = 0
        best = 0

        for r in range(len(s)):
            c = s[r]
            mapping[c] = mapping.get(c, 0) + 1

            max_char, max_count = max(mapping.items(), key=lambda x: x[1])

            if ((r - l + 1) - max_count > k):
                mapping[s[l]] -= 1
                l += 1
            else:
                best = max(best, r - l + 1)

        return best

            

        
