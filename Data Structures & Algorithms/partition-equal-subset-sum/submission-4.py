class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)

        if s % 2:
            return False
        
        goal = s // 2

        visited = set()

        def dfs(index, partial_sum):
            if partial_sum > goal or (index, partial_sum) in visited:
                return False
            if partial_sum == goal:
                return True
            
            visited.add((index, partial_sum))

            if index < len(nums):
                if dfs(index + 1, partial_sum + nums[index]) or dfs(index + 1, partial_sum):
                    return True
            
            return False
        
        return dfs(0, 0)