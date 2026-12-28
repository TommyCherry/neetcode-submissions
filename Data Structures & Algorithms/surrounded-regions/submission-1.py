class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])

        covered = set()
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def dfs(r, c):
            if board[r][c] != "O" or (r, c) in covered:
                return
            
            covered.add((r, c))

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    dfs(nr, nc)
            
        for r in range(m):
            dfs(r, 0)
            dfs(r, n - 1)
        for c in range(n):
            dfs(0, c)
            dfs(m - 1, c)

        for r in range(m):
            for c in range(n):
                if (r, c) not in covered:
                    board[r][c] = "X"