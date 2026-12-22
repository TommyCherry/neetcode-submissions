class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0

        ans = 0
        visited = set()
        
        while r < len(s):
            if s[r] in visited:
                while l < r and s[l] != s[r]:
                    visited.remove(s[l])
                    l += 1
                l += 1
            
            ans = max(ans, r - l + 1)
            
            visited.add(s[r])
            r += 1
        
        return ans