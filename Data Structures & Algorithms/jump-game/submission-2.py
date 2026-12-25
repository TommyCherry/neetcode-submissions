class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for i, num in enumerate(nums):
            # TODO: Check whether i is reachable
            if farthest < i:
                return False
            farthest = max(farthest, i + nums[i])
            # TODO: Update farthest

        return True