class Solution:

    def maxProfit(self, prices: List[int]) -> int:
        MAX_PRICE = 100
        lowestSeen = MAX_PRICE + 1
        bestProfit = 0

        for i in range(len(prices)):
            # if sell today
            if ((prices[i] - lowestSeen) > bestProfit):
                bestProfit = prices[i] - lowestSeen

            lowestSeen = min(lowestSeen, prices[i])

        return bestProfit
