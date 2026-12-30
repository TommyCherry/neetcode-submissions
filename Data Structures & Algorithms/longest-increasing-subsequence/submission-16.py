class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = [nums[0]]

        for i in range(1, len(nums)):
            l, r = 0, len(tails)
            while l < r:
                mid = (l + r) // 2
                if tails[mid] < nums[i]:
                    l = mid + 1
                else:
                    r = mid
            if l == len(tails):
                tails.append(nums[i])
            else:
                tails[l] = nums[i]
                print(tails)
        
        return len(tails)