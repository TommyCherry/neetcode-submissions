class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        t_freq = {}
        s_freq = {}

        for char in t:
            t_freq[char] = t_freq.get(char, 0) + 1
        
        need = len(t_freq)
        have = 0
        best_length = float("inf")
        bestL, bestR = 0, 0

        for r, char in enumerate(s):
            s_freq[char] = s_freq.get(char, 0) + 1
            
            if char in t_freq and s_freq[char] == t_freq[char]:
                have += 1
            
            while have == need:
                if r - l + 1 < best_length:
                    best_length = r - l + 1
                    bestL = l
                    bestR = r

                s_freq[s[l]] -= 1
                if s[l] in t_freq and s_freq[s[l]] < t_freq[s[l]]:
                    have -= 1
                l += 1
        return (s[bestL:bestR + 1] if best_length != float("inf") else "")
            

