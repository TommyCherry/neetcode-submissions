class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        ans = []
        combo = []

        def dfs(i, total):
            if total == target:
                if not ans or combo != ans[-1]:
                    ans.append(combo.copy())
                return
            
            if total > target or i == len(candidates):
                return
            
            combo.append(candidates[i])
            dfs(i + 1, total + candidates[i])

            combo.pop()
            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1
            
            dfs(i + 1, total)
        
        dfs(0, 0)
        return ans