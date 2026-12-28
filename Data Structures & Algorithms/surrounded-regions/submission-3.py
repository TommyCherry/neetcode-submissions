class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def dfs(r, c):
            if board[r][c] != "O":
                return

            stack = [(r, c)]
            board[r][c] = "T"

            while stack:
                r, c = stack.pop()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    # TODO: Check bounds
                    if 0 <= nr < m and 0 <= nc < n:
                        if board[nr][nc] == "O":
                            board[nr][nc] = "T"
                            stack.append((nr, nc))
            
        for r in range(m):
            dfs(r, 0)
            dfs(r, n - 1)
        
        for c in range(n):
            dfs(0, c)
            dfs(m - 1, c)

        for r in range(m):
            for c in range(n):
                if board[r][c] == "T":
                    board[r][c] = "O"
                else:
                    board[r][c] = "X"