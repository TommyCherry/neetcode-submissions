class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)

        if s % 2:
            return False
        
        goal = s // 2

        visited = set()

        possible = [False] * (goal + 1)
        possible[0] = True

        for num in nums:
            for i in range(goal - num, -1, -1):
                if possible[i]:
                    if i + num == goal:
                        return True
                    if i + num < goal:
                        possible[i + num] = True
        
        return False