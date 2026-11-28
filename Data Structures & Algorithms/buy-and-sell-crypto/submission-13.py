class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        profit_max = 0
        while right < len(prices):
            if prices[right] < prices[left]:
                left = right
            profit = prices[right] - prices[left]
            profit_max = max(profit, profit_max)
            right += 1
        return profit_max