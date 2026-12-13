class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start = 0
        max_profit = 0

        for i in range(len(prices)):
            if prices[start] < prices[i]:
                profit = prices[i] - prices[start]
                max_profit = max(max_profit, profit)
            else:
                start = i
        return max_profit