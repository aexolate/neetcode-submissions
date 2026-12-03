class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k <= 0 or not nums:
            return []

        buckets = [[] for _ in range(len(nums) + 1)]

        c = Counter(nums)
        for num, freq in c.items():
            buckets[freq].append(num)
            
        res = []

        for i in range(len(nums), 0, -1):
            if len(buckets[i]) > 0:
                res.extend(buckets[i])
            
            if len(res) >= k:
                return res[:k]

        return res