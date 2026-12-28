class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []

        def dfs(i, j, string):
            if i == n and j == n:
                ans.append(string)
                return
            
            if j < i:
                dfs(i, j + 1, string + ")")
            
            if i < n:
                dfs(i + 1, j, string + "(")

        dfs(0, 0, "")
        return ans
    