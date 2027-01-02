class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}

        def dfs(index, partial_sum):
            if partial_sum == amount:
                return 1

            if partial_sum > amount or index == len(coins):
                return 0

            if (index, partial_sum) in memo:
                return memo[(index, partial_sum)]

            include = dfs(index, partial_sum + coins[index])
            exclude = dfs(index + 1, partial_sum)

            # Combine and cache the results

            memo[(index, partial_sum)] = include + exclude
            return include + exclude
            

        return dfs(0, 0)