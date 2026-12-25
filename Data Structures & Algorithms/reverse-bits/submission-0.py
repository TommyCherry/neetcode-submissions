class Solution:
    def reverseBits(self, n: int) -> int:
        for i in range(16):
            a, b = (n >> i) & 1, (n >> (31 - i)) & 1
            if a != b:
                mask1 = 1 << i
                mask2 = 1 << (31 - i)
                n ^= mask1
                n ^= mask2
        return n