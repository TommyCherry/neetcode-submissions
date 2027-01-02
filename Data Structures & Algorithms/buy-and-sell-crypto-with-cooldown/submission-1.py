class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        hold = float("-inf")
        sold = float("-inf")
        rest = 0

        for i in range(n):
            hold, sold, rest = (
                max(hold, rest - prices[i]),
                hold + prices[i],
                max(rest, sold)
            )

        return max(hold, sold, rest)