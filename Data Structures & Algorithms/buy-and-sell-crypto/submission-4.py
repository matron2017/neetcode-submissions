class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        smallest = float('inf')
        n = len(prices)
        max_profit = 0
        for i in range(n):
            if prices[i] < smallest:
                smallest = prices[i]
                continue

            profit = prices[i] - smallest
            max_profit = max(profit, max_profit)
        
        return max_profit