class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        letters = [0] * 26

        for char in s1:
            letters[ord(char) - ord('a')] += 1
        
        curr = [0] * 26
        l, r = 0, 0
        
        for r in range(len(s2)):
            if curr == letters:
                return True
            
            r_index = ord(s2[r]) - ord('a')
            curr[r_index] += 1
            
            while l <= r and curr[r_index] > letters[r_index]:
                curr[ord(s2[l]) - ord('a')] -= 1
                l += 1
            
        return curr == letters