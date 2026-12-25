class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [0] * (n + 1)

        for i in range(1, m + 1):
            diagonal = 0

            for j in range(1, n + 1):
                # TODO: Preserve a value before overwriting
                temp = dp[j]

                if text1[i - 1] == text2[j - 1]:
                    # TODO
                    dp[j] = diagonal + 1
                else:
                    # TODO
                    dp[j] = max(dp[j - 1], dp[j])

                # TODO: Update diagonal for the next iteration
                diagonal = temp

        return dp[n]