class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = [float("inf")] * len(cost)
        dp[0], dp[1] = cost[0], cost[1]

        for i in range(len(cost) - 2):
            dp[i + 2] = min(dp[i], dp[i + 1]) + cost[i + 2]
        
        return min(dp[-1], dp[-2])