class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        ROWS, COLS = len(grid), len(grid[0])

        fresh = sum(row.count(1) for row in grid)

        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while fresh:
            copy = [row.copy() for row in grid]

            for r in range(ROWS):
                for c in range(COLS):
                    
                    if copy[r][c] != 1:
                        continue

                    for dr, dc in dirs:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < ROWS and 0 <= nc < COLS:
                            if copy[nr][nc] == 2:
                                grid[r][c] = 2
                                fresh -= 1
                                break
            minutes += 1
            if copy == grid:
                return -1
        
        return minutes                   