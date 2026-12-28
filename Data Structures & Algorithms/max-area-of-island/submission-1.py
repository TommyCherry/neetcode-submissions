class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        ans = 0

        dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        
        def dfs(r, c):            
            if grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            area = 1

            for dx, dy in dirs:
                nr = r + dy
                nc = c + dx

                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    area += dfs(nr, nc)
                    
            return area

        for r in range(ROWS):
            for c in range(COLS):
                ans = max(ans, dfs(r, c))
        return ans