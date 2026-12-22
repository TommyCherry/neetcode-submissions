class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        visited = set(nums)
        
        if len(nums) < 2:
            return len(nums)
        
        ans = 1
        for n in nums:
            if n - 1 not in visited:
                i = 1
                while n + i in visited:
                    i += 1
                ans = max(ans, i)
        
        return ans