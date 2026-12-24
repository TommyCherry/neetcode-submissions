class Solution:
    def numDecodings(self, s: str) -> int:
        a, b = 0, 1

        prev = 0
        
        for num in s:
            num = int(num)
            can_combine = 10 <= prev * 10 + num <= 26

            if not can_combine and num == 0:
                return 0
            if num == 0:
                new_b = a
            elif can_combine:
                new_b = a + b
            else:
                new_b = b
            a, b = b, new_b
            prev = num
        
        return b