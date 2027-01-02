class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)

        if s % 2:
            return False
        
        goal = s // 2

        visited = set()

        possible = {0}

        for i in range(len(nums)):
            for p in possible.copy():
                possible.add(p + nums[i])
        
        return goal in possible