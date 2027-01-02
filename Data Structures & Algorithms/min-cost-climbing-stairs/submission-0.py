class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        a, b = cost[0], cost[1]

        for i in range(len(cost) - 2):
            a, b = min(b, a + cost[i + 1]), min(a, b) + cost[i + 2]
        
        return min(a, b)

        # initialize: 1 2
        # i=0: 2 2
        # 1: 2 4
        #2: 4 3
        #3: 3 4
        #4: 4 5