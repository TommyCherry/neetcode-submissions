class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        ans = float("inf")

        
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        visiting = set()

        def dfs(pos, target):
            if pos == [n - 1, n - 1]:
                return True
            
            r, c = pos
            if grid[r][c] > target or (r, c) in visiting:
                return False
            
            visiting.add((r, c))
            
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    if dfs([nr, nc], target):
                        return True

            return False

        l, r = max(grid[0][0], grid[-1][-1]), n ** 2 - 1
        
        while l < r:
            mid = (l + r) // 2
            visiting.clear()
            if dfs([0, 0], mid):
                r = mid
            else:
                l = mid + 1
        
        return l