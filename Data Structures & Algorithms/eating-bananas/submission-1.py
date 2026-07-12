class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        min_k = max(piles)

        while l <= r:
            k = (l + r) // 2

            hours = 0
            for i, v in enumerate(piles):
                hours += math.ceil(v / k)
            print(k, hours)

            if hours > h:
                l = k + 1
            elif hours <= h:
                min_k = min(min_k, k)
                r = k - 1

        return min_k
