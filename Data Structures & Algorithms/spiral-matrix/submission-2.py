class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])

        ans = []

        r, c = 0, 0
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0
        for i in range(m * n):
            ans.append(matrix[r][c])
            matrix[r][c] = None

            dr, dc = directions[d]
            nr = r + dr
            nc = c + dc
            if not (
                0 <= nr < m and
                0 <= nc < n and
                matrix[nr][nc] is not None
            ):
                d = (d + 1) % 4
            r += directions[d][0]
            c += directions[d][1]
        return (ans)

