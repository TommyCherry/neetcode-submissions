class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            nums = [i for i in board[row] if i != "."]
            if len(nums) != len(set(nums)):
                return False
        
        for col in range(9):
            nums = [board[row][col] for row in range(9) if board[row][col] != "."]
            if len(nums) != len(set(nums)):
                return False
        
        for box in range(9):
            r, c = divmod(box, 3)
            r *= 3
            c *= 3
            nums = []
            for i in range(3):
                for j in range(3):
                    if board[r + i][c + j] != ".":
                        nums.append(board[r + i][c + j])
            if len(nums) != len(set(nums)):
                return False
        return True
            
            