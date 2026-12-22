from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for i, s in enumerate(strs):
            if frozenset(Counter(s).items()) in groups:
                groups[frozenset(Counter(s).items())].append(i)
            else:
                groups[frozenset(Counter(s).items())] = [i]
        ans = []
        for g in groups:
            ans.append([strs[i] for i in groups[g]])
        return ans