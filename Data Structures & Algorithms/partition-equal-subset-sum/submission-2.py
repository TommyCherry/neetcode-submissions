class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)

        if s % 2:
            return False
        
        goal = s // 2

        visited = set()

        def dfs(index, partial_sum):
            partial_sum += nums[index]

            if (index, partial_sum) in visited:
                return False
                
            visited.add((index, partial_sum))
            
            if partial_sum > goal:
                return False

            if partial_sum == goal:
                return True

            for i in range(index + 1, len(nums)):
                if dfs(i, partial_sum):
                    return True
            
            return False
        
        for i in range(len(nums)):
            if dfs(i, 0):
                return True
        
        return False