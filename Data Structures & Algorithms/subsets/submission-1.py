class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        pre = []

        def dfs(i):
            if i == len(nums):
                # TODO: Record the completed subset
                ans.append(pre.copy())
                return

            # TODO: Explore including nums[i]
            pre.append(nums[i])
            dfs(i + 1)
            
            pre.pop()
            dfs(i + 1)

        dfs(0)
        return ans