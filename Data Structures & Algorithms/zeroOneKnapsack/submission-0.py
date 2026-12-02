class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dp = [0] * (capacity + 1)
        for p, w in zip(profit, weight):
            for c in range(capacity, w - 1, -1):
                dp[c] = max(dp[c], dp[c - w] + p)

        return dp[capacity]
                