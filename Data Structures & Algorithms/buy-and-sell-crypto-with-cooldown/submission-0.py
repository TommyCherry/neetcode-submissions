class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        hold = [float("-inf")] * (n + 1)
        sold = [float("-inf")] * (n + 1)
        rest = [0] * (n + 1)

        for i in range(n):
            hold[i + 1] = max(hold[i], rest[i] - prices[i]) 
            sold[i + 1] = hold[i] + prices[i]
            rest[i + 1] = max(rest[i], sold[i])
        
        return max(hold[-1], sold[-1], rest[-1])