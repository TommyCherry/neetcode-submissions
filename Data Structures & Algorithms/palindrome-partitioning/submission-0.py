class Solution:
    def partition(self, s: str) -> List[List[str]]:
        palindromes = [[] for _ in range(len(s))]
        
        ans = []

        for i in range(len(s)):
            l, r = i, i
            
            while (l >= 0 and r < len(s)) and s[l] == s[r]:
                palindromes[l].append(r)
                l -= 1
                r += 1
                

            l, r = i, i + 1
            while (l >= 0 and r < len(s)) and s[l] == s[r]:
                palindromes[l].append(r)
                l -= 1
                r += 1
                
        partition = []
        def dfs(l):
            if l == len(s):
                ans.append(partition.copy())
                return
            
            for r in palindromes[l]:
                partition.append(s[l:r+1])
                dfs(r+1)
                partition.pop()
        
        dfs(0)
        return ans