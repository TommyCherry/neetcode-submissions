class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)

        dp = [0] * (n + 1)

        for i in range(len(text1)):
            diagonal = 0

            for j in range(len(text2)):
                temp = dp[j + 1]

                if text1[i] == text2[j]:
                    dp[j + 1] = diagonal + 1
                else:
                    dp[j + 1] = max(dp[j], dp[j + 1])
                
                diagonal = temp
        
        return dp[n]