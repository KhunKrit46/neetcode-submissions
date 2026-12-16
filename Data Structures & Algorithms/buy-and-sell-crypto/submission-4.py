class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [7,1,5,3,6,4]
        l, r = 0, 1 
        n = len(prices)
        if n <= 1:
            return 0
        max_profit = 0
        while r < n:
            if prices[r] >= prices[l]:
                max_profit = max(max_profit, prices[r] - prices[l])
                r += 1
            else:
                l = r
                r += 1
            print(max_profit)
        return max_profit

        
