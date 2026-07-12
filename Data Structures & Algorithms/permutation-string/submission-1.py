class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        k = len(s1)

        s1c = [0] * 26
        wind = [0] * 26

        for s in s1:
            s1c[ord(s) - ord('a')] += 1

        # initialize
        for i in range(k):
            wind[ord(s2[i]) - ord('a')] += 1

        if s1c == wind:
            return True

        for r in range(len(s1), len(s2)):
            print(s2[r], s2[r - k + 1])

            wind[ord(s2[r]) - ord('a')] += 1
            wind[ord(s2[r - k]) - ord('a')] -= 1

            if s1c == wind:
                return True
        
        return False


# 0 1 2 3 4
