class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            num = 0
            while s[i] != '#':
                num = num * 10 + int(s[i])
                i += 1
            res.append(s[i + 1 : i + 1 + num])
            i += num + 1
        return res

