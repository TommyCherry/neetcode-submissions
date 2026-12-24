class Solution:
    def longestPalindrome(self, s: str) -> str:
        length = 0
        start = 0


        def expand(l, r):
            nonlocal start, length
            count = 1 + (not l == r)
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > length:
                start = l + 1
                length = r - l - 1
        
        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
 
        return s[start:start + length]
