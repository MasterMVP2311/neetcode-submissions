class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        mx = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                if prices[j] - prices[i] > mx:
                    mx = prices[j]-prices[i]
                    profit = mx
        return profit