class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dct = defaultdict(int)
        t_dct = defaultdict(int)

        for l in s:
            s_dct[l] += 1
        
        for l in t:
            t_dct[l] += 1


        return s_dct == t_dct