class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = set()
        for i, n in enumerate(nums):
            if target - n in visited:
                return([nums.index(target - n), i])
            visited.add(n)
            