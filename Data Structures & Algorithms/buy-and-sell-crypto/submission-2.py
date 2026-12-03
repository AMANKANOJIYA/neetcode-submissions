class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        x = 0
        y = 1
        while y<len(prices):
            prof = prices[y]-prices[x]
            if prof<0:
                x = y
            if prof>profit:
                profit = prof
            y+=1 
        return profit