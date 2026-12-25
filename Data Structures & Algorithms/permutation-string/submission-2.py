class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        letters = [0] * 26
        curr = [0] * 26
        k = len(s1)

        for char in s1:
            letters[ord(char) - ord('a')] += 1
        
        for r in range(len(s2)):
            curr[ord(s2[r]) - ord('a')] += 1

            if r >= k:
                curr[ord(s2[r - k]) - ord('a')] -= 1
            
            if curr == letters:
                return True
        return curr == letters
            