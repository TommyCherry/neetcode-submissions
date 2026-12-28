class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def dfs(i, pre):
            if i == len(nums):
                # TODO: Record the completed subset
                ans.append(pre)
                return

            # TODO: Explore including nums[i]
            dfs(i + 1, pre + [nums[i]])

            # TODO: Explore excluding nums[i]
            dfs(i + 1, pre)

        dfs(0, [])
        return ans