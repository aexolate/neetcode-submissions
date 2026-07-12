class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:
            x, y = -heapq.heappop(stones), -heapq.heappop(stones)

            if x == y:
                continue
            elif x < y:
                heapq.heappush(stones, -(y - x))
            else:
                heapq.heappush(stones, -(x - y))

        if len(stones) >= 1:
            return -stones[-1]
        else:
            return 0