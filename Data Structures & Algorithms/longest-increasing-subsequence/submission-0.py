class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)
        
        for i, num1 in enumerate(nums):
            for j, num2 in enumerate(nums[:i+1]):
                if num2 < num1:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp) + 1