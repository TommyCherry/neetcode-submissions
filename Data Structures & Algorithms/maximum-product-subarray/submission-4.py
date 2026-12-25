class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = curr_min = ans = nums[0]

        for num in nums[1:]:
            curr_max, curr_min = (
                max(num, curr_max * num, curr_min * num),
                min(num, curr_min * num, curr_max * num)
            )
            ans = max(ans, curr_max)
        return ans