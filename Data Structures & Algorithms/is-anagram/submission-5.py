class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = {}

        for char in s:
            s_freq[char] = s_freq.get(char, 0) + 1
        for char in t:
            if char not in s_freq:
                return False
            s_freq[char] -= 1
        for val in s_freq.values():
            if val != 0:
                return False
        return True