class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for s in strs:
            h = hash(str(sorted(s)))

            if h not in hashmap:
                hashmap[h] = [s]
            else:
                hashmap[h].append(s)

        return list(hashmap.values())