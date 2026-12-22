class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        nums.sort()
        def dfs(min_i, combo, target):
            for j in range(min_i, len(nums)):
                remaining = target - nums[j]
                if remaining < 0:
                    break
                combo.append(nums[j])
                if remaining == 0:
                    ans.append(tuple(combo))
                    combo.pop()
                    break
                
                dfs(j, combo, remaining)
                combo.pop()
        dfs(0, [], target)
        return [list(i) for i in ans]