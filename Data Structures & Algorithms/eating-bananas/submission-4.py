class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = max(piles)

        min_k = k
        best_t = 9999999999

        l = 1
        r = k

        while l <= r:
            m = (l + r) // 2
            time_needed = 0
            for p in piles:
                time_needed += math.ceil(p / m)

            print(m)

            if time_needed <= h: # good
                print('good')
                min_k = min(min_k, m)
                r = m - 1
            else:
                l = m + 1


        return min_k
            
        

