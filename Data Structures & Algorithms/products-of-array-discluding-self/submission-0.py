class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pref = [1] * (len(nums) + 1)
        suff = [1] * (len(nums) + 1)

        for i in range(len(nums)):
            pref[i + 1] = pref[i] * nums[i]
            suff[n - i - 1] = suff[n - i] * nums[n - i - 1]
        return [pref[i] * suff[i + 1] for i in range(len(nums))]
        