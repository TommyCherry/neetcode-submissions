class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [1] * (len(s) + 1)

        prev = 0

        for i, char in enumerate(s):
            char = int(char)
            num = prev * 10 + char

            if char == 0:
                if prev not in (1, 2):
                    return 0
                else:
                    dp[i + 1], dp[i] = dp[i - 1], dp[i - 1]
            elif 10 <= num <= 26:
                dp[i + 1] = dp[i] + dp[i - 1]
            else:
                dp[i + 1] = dp[i]

            prev = char

        return dp[-1]