class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 0

        max_profit = 0

        while r < len(prices):
            # If BUYING is lesser than SELLING
            if prices[l] < prices[r]:
                max_profit = max(max_profit, prices[r] - prices[l])
            else:
                l = r

            r += 1

        return max_profit