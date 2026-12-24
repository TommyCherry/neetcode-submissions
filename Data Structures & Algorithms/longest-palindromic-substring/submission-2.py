class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = 0
        string = ""

        for center in range(len(s)):
            l, r = center - 1, center + 1

            count = 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 2
                l -= 1
                r += 1
            if count > ans:
                ans = count
                string = s[l + 1 : r]
        
        for center1 in range(len(s) - 1):
            center2 = center1 + 1
            if s[center1] == s[center2]:
                count = 2
                l, r = center1 - 1, center2 + 1
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    count += 2
                    l -= 1
                    r += 1
                if count > ans:
                    ans = count
                    string = s[l + 1 : r]
        return string
