class Solution:

    def maxProfit(self, prices: List[int]) -> int:
        lowest_seen = prices[0]
        best_profit = 0

        for price in prices:
            best_profit = max(best_profit, price - lowest_seen)
            lowest_seen = min(lowest_seen, price)

        return best_profit
