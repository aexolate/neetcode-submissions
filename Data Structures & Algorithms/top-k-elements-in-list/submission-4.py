class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]
        mapping = {} # maps the digit to its frequency

        for n in nums:
            if n not in mapping:
                mapping[n] = 1
                freq[1].append(n)
            else:
                freq[mapping[n]].remove(n)
                freq[mapping[n] + 1].append(n)
                mapping[n] += 1

        res = []
        idx = len(nums)
        while k > 0:
            if len(freq[idx]) > 0:
                n = freq[idx].pop()
                res.append(n)
                k -= 1
            else:
                idx -= 1

        return res