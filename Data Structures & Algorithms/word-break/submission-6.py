class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for l in range(len(s)):
            if not dp[l]:
                continue
            
            for w in wordDict:
                if s.startswith(w, l):
                    dp[l + len(w)] = True
                    
        return dp[-1]