class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        
        pacific = set()
        atlantic = set()

        directions = [(-1, 0), (0, 1), (0, -1), (1, 0)]
        
        def dfs(r, c, visited):
            if (r, c) in visited:
                return
            visited.add((r, c))

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (
                    0 <= nr < ROWS and
                    0 <= nc < COLS and
                    heights[nr][nc] >= heights[r][c]
                ):
                    dfs(nr, nc, visited)
        for c in range(COLS):
            dfs(0, c, pacific)
            dfs(ROWS - 1, c, atlantic)
        
        for r in range(ROWS):
            dfs(r, 0, pacific)
            dfs(r, COLS - 1, atlantic)
        
        return [[r, c] for r, c in (pacific & atlantic)]