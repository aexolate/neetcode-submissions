class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]
        mapping = {} # maps the digit to its frequency

        for n in nums:
            mapping[n] = 1 + mapping.get(n, 0)
        
        for n, cnt in mapping.items():
            freq[cnt].append(n)

        res = []
        idx = len(nums)
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        return []