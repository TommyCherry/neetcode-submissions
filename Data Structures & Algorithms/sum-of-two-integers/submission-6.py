class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFF
        MAX_INT = 0x7FF
        
        while b:
            a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
        
        return a if a <= MAX_INT else ~(a ^ MASK)