class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hi = 0
        ans = 0
        for price in reversed(prices):
            ans = max(ans, hi - price)
            hi = max(hi, price)
        return ans
            

        

                