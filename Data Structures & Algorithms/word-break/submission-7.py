class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for l in range(len(s)):
            if not dp[l]:
                continue
            
            for w in wordDict:
                i = 0
                while l + i < len(s) and i < len(w) and s[l + i] == w[i]:
                    i += 1
                if i == len(w):
                    dp[l + len(w)] = True

        return dp[-1]