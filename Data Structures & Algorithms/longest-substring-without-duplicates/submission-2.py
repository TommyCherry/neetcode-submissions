class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0

        ans = 0
        last_seen = {}
        
        for r, char in enumerate(s):
            if char in last_seen:
                l = max(l, last_seen[char] + 1)
            
            last_seen[char] = r
            ans = max(ans, r - l + 1)
        
        return ans