class Solution:

    def maxProfit(self, prices: List[int]) -> int:
        lowestSeen = prices[0]
        bestProfit = 0

        for i in range(len(prices)):
            bestProfit = max(bestProfit, prices[i] - lowestSeen)
            lowestSeen = min(lowestSeen, prices[i])

        return bestProfit
