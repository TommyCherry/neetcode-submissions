class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        ans = -10

        neg, pos = 0, 0

        for num in nums:
            if num < 0:
                pos, neg = neg * num, min(pos * num, num)
            elif num > 0:
                pos, neg = max(num, pos * num), neg * num
            else:
                neg = pos = 0
            
            ans = max(ans, pos)
        
        return ans