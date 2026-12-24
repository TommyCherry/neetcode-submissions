class Solution:
    def rob(self, nums: List[int]) -> int:
        ans = 0
        if len(nums) == 1:
            return nums[0]
        a, b = 0, 0
        c, d = 0, 0
        for i in range(len(nums) - 1):
            a, b = b, max(a + nums[i], b)
            c, d = d, max(c + nums[i + 1], d)
        
        return max(b, d)
