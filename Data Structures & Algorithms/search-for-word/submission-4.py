class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        
        visited = set()

        def dfs(i, row, col):
            if (
                not (0 <= row < ROWS and 0 <= col < COLS)
                or (row, col) in visited
                or board[row][col] != word[i]
            ):   
                return False
            
            if i == len(word) - 1:
                return True
            
            visited.add((row, col))

            for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                if dfs(i + 1, row + dr, col + dc):
                    return True
            
            visited.remove((row, col))
            return False
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(0, r, c):
                    return True
        return False