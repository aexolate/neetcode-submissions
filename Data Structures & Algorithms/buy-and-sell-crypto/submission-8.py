class Solution:

    def maxProfit(self, prices: List[int]) -> int:
        lowestSeen = prices[0]
        bestProfit = 0

        for price in prices:
            bestProfit = max(bestProfit, price - lowestSeen)
            lowestSeen = min(lowestSeen, price)

        return bestProfit
