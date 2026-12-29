class Solution:
    def numDecodings(self, s: str) -> int:
        a, b = 1, 1
        prev = 0

        for char in s:
            char = int(char)
            num = prev * 10 + char
            
            if char == 0:
                if prev not in (1, 2):
                    return 0
                else:
                    b = a
            elif 10 <= num <= 26:
                a, b = b, a + b
            else:
                a = b
            
            prev = char
        return b