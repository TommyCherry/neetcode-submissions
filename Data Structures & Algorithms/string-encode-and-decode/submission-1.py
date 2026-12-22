class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += f"{len(s)}#{s}"
        return res
    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        num = 0
        while i < len(s):
            if s[i] == "#":
                ans.append(s[i + 1:i + 1 + num])
                i = i + 1 + num
                num = 0
            else:
                num *= 10
                num += int(s[i])
                i += 1

        return ans
