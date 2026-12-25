class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)
        for num in range(1, n + 1):
            ones = 0
            ans[num] = 1 + ans[num & num - 1]
        if n == 0:
            return [0]
        else:
            return ans