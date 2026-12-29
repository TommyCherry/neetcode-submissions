class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in wordDict:
                j = i - len(word)
                if j >= 0 and s.startswith(word, j) and dp[j]:
                    dp[i] = True
        return dp[-1]