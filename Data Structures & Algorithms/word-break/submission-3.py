class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        start_end = [set() for _ in range(len(s))]

        for w in wordDict:
            if len(w) > len(s):
                continue
            for l in range(len(s)):
                i = 0
                while l + i < len(s) and s[l + i] == w[i]:
                    i += 1
                    if i == len(w):
                        start_end[l].add(l + i - 1)
                        break
        
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for l in range(len(s)):
            if not dp[l]:
                continue
            for r in start_end[l]:
                if dp[l] == True:
                    dp[r + 1] = True
        return dp[-1]