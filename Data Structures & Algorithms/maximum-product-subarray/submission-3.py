class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = curr_min = ans = nums[0]

        for num in nums[1:]:
            if num > 0:
                curr_max = max(num, curr_max * num)
                curr_min = min(num, curr_min * num)
            elif num < 0:
                curr_max, curr_min = max(num, curr_min * num), min(num, curr_max * num)

            else:
                curr_max = curr_min = 0
            ans = max(ans, curr_max, curr_min)
        return ans