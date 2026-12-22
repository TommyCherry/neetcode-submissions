class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        visited = set()
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                complement = -nums[i] - nums[j]
                if complement in visited:
                    res.add(tuple(sorted([nums[i], nums[j], complement])))
            visited.add(nums[i])
        return [list(t) for t in res]