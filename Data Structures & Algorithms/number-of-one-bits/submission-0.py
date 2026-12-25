class Solution:
    def hammingWeight(self, n: int) -> int:
        ans = 0
        for power in range(31, -1, -1):
            if 2 ** power <= n:
                n -= (2 ** power)
                ans += 1
                if n == 0:
                    break
        return ans