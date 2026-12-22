class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        l = r = 0
        ans = 0
        while r < len(s):
            freq[s[r]] = freq.get(s[r], 0) + 1

            while max(freq.values()) + k < r - l + 1:
                freq[s[l]] -= 1
                l += 1
            
            r += 1
            ans = max(ans, r - l)
            
        return ans