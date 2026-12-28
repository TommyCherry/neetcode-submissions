class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digToLetter = {
            "2": "abc", "3": "def", "4": "ghi",
            "5": "jkl", "6": "mno", "7": "pqrs",
            "8": "tuv", "9": "wxyz"
        }

        ans = []
        if not digits:
            return ans

        def dfs(i, string):
            if i == len(digits):
                ans.append(string)
                return
                            
            for char in digToLetter[digits[i]]:
                dfs(i + 1, string + char)
        
        dfs(0, "")
        return ans