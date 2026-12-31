class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn = prices[0]
        mx = 0

        for pr in prices:
            mx = max(mx, pr - mn)
            mn = min(mn, pr)
        return mx