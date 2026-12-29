class Solution:
    def numDecodings(self, s: str) -> int:
        a, b = 1, 1

        prev = 0

        for char in s:
            num = prev * 10 + int(char)
            
            if int(char) == 0:
                if prev not in (1, 2):
                    return 0
                else:
                    a, b = a, a
            elif 10 <= num <= 26:
                a, b = b, a + b
            else:
                a, b = b, b
            
            prev = int(char)
        return b