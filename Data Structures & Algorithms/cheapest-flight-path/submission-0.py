class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        min_costs = [float("inf")] * n
        min_costs[src] = 0

        for i in range(k + 1):
            temp = min_costs.copy()

            for from_i, to_i, price_i in flights:
                if min_costs[from_i] == float("inf"):
                    continue
                temp[to_i] = min(temp[to_i], min_costs[from_i] + price_i)

            min_costs = temp

        return -1 if min_costs[dst] == float("inf") else min_costs[dst]