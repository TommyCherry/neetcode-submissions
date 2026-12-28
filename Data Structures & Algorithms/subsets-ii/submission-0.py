class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        subset = []

        def dfs(i):
            # TODO: Base case
            if i == len(nums):
                ans.append(subset.copy())
                return

            # TODO: Include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            # TODO: Backtrack
            subset.pop()

            # TODO: Exclude nums[i], avoiding duplicates
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            dfs(i + 1)

        dfs(0)
        return ans