class Solution:
    def partition(self, s: str) -> List[List[str]]:
        palindromes = [[] for _ in range(len(s))]
        
        for i in range(len(s)):
            l, r = i, i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                palindromes[l].append(r)
                l -= 1
                r += 1
            
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                palindromes[l].append(r)
                l -= 1
                r += 1
        
        ans = []
        partition = []
        def dfs(i):
            if i == len(s):
                ans.append(partition.copy())
                return

            for r in palindromes[i]:
                partition.append(s[i:r+1])
                dfs(r+1)
                partition.pop()
        dfs(0)
        return ans