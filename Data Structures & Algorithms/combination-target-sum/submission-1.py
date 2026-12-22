class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(min_i, combo, target):
            for i in range(min_i, len(nums)):
                remaining = target - nums[i]
                if remaining < 0:
                    continue
                combo.append(nums[i])
                if remaining == 0:
                    ans.append(combo.copy())
                else:
                    dfs(i, combo, remaining)
                combo.pop()
        dfs(0, [], target)
        return ans