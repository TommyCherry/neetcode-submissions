class Solution:
    def countSubstrings(self, s: str) -> int:
        ans = 0

        def expand(l, r):
            nonlocal ans
            count = 1 + (not l == r)
            while l >= 0 and r < len(s) and s[l] == s[r]:
                ans += 1
                l -= 1
                r += 1
        
        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
 
        return ans