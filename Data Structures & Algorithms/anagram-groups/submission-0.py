class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for s in strs:
            freq = [0] * 26
            for c in str.lower(s):
                freq[ord(c) - ord('a')] += 1

            hashmap[tuple(freq)].append(s)

        return hashmap.values()