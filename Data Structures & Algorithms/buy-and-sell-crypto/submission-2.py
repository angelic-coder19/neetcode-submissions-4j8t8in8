class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit, lowest = 0, prices[0]
        for price in prices:
            if price > lowest:
                max_profit = max(max_profit, price - lowest)
            else:
                lowest = price
        
        return max_profit