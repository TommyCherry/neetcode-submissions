class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digToLetter = {2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz"}

        ans = []

        def dfs(i, string):
            if i == len(digits):
                if string:
                    ans.append(string)
                return
            
            digit = int(digits[i])
            
            for char in digToLetter[digit]:
                dfs(i + 1, string + char)
        
        dfs(0, "")
        return ans