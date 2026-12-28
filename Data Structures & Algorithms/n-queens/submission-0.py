class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        cols = set()
        diags = set()
        anti_diags = set()

        ans = []
        layout = [["."] * n for _ in range(n)]

        def dfs(r):
            if r == n:
                ans.append(["".join(row) for row in layout])
                return

            for c in range(n):
                # TODO: Check for column or diagonal conflicts
                if c in cols or r - c in diags or r + c in anti_diags:
                    continue

                # TODO: Place queen and update sets
                layout[r][c] = "Q"
                cols.add(c)
                diags.add(r-c)
                anti_diags.add(r+c)

                dfs(r + 1)

                # TODO: Remove queen and undo set changes
                layout[r][c] = "."
                cols.remove(c)
                diags.remove(r-c)
                anti_diags.remove(r+c)
        dfs(0)
        return ans
        
