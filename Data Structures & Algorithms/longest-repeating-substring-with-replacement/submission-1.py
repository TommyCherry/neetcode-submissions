class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        l = 0
        ans = 0
        
        for r, char in enumerate(s):
            freq[char] = freq.get(char, 0) + 1

            while max(freq.values()) + k < r - l + 1:
                freq[s[l]] -= 1
                l += 1

            ans = max(ans, r - l + 1)
            
        return ans