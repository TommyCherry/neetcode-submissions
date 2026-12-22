class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occurrences = {}

        for num in nums:
            occurrences[num] = occurrences.get(num, 0) + 1
        
        max_length = 0
        for num in occurrences:
            if num - 1 not in occurrences:
                i = 0
                while num + i in occurrences:
                    i += 1
                max_length = max(max_length, i)
        return max_length