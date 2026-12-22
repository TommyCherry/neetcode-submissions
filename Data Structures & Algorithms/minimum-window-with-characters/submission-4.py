class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        s_freq = {}
        t_freq = {}

        bestL = bestR = 0
        best_length = float("inf")

        for char in t:
            t_freq[char] = t_freq.get(char, 0) + 1
        
        need = len(t_freq)
        have = 0

        for r, char in enumerate(s):
            s_freq[char] = s_freq.get(char, 0) + 1
            if char in t_freq and s_freq[char] == t_freq[char]:
                have += 1
            
            while need == have:
                if r - l + 1 < best_length:
                    best_length = r - l + 1
                    bestL, bestR = l, r
                s_freq[s[l]] -= 1
                if s[l] in t_freq and s_freq[s[l]] < t_freq[s[l]]:
                    have -= 1
                l += 1
        return s[bestL:bestR+1] if best_length != float("inf") else ""