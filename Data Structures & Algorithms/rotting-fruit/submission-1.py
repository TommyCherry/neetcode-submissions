from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        ROWS, COLS = len(grid), len(grid[0])

        fresh = sum(row.count(1) for row in grid)

        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        queue = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r, c))
        
        while fresh and queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == 1:
                            fresh -= 1
                            grid[nr][nc] = 2
                            queue.append((nr, nc))
            minutes += 1
        
        return minutes if fresh == 0 else -1