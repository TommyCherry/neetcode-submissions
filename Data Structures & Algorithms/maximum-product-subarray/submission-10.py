class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        neg = pos = ans = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            neg, pos = (
                min(num, neg*num, pos*num),
                max(num, neg*num, pos*num)
            )
            
            ans = max(ans, pos)
        
        return ans