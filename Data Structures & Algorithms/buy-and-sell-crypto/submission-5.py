class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buyDay = 0
        buyPrice = 101
        sellDay = 0
        sellPrice = -1
        bestProfit = 0

        for i in range(len(prices)):
            todayPrice = prices[i]

            if todayPrice < buyPrice:
                bestProfit = max(bestProfit, sellPrice - buyPrice)
                
                buyDay = i
                sellDay = i
                buyPrice = todayPrice
                sellPrice = todayPrice

            if todayPrice > sellPrice:
                sellDay = i
                sellPrice = todayPrice

        print(f'buy {buyDay} sell {sellDay}')
        return max(bestProfit, sellPrice - buyPrice)