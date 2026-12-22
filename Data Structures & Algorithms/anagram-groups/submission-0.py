class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            counts = [0] * 26
            for char in s:
                counts[ord(char) - ord("a")] += 1
            
            key = tuple(counts)
            if key not in groups:
                groups[key] = []
            groups[key].append(s)
        return [g for g in groups.values()]
        
                
        