from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            key = frozenset(Counter(s).items())
            if key not in groups:
                groups[key] = []
            groups[frozenset(Counter(s).items())].append(s)
        return list(groups.values())