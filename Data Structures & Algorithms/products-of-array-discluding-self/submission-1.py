class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        pref = [1] * (N + 1)
        suff = [1] * (N + 1)
        
        for i in range(N):
            pref[i + 1] = pref[i] * nums[i]
            suff[N - i - 1] = suff[N - i] * nums[N - i - 1]
        
        return [pref[i] * suff[i + 1] for i in range(N)]