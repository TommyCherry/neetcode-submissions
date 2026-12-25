class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = [nums[0]]

        for num in nums:
            l, r = 0, len(tails)

            while l < r:
                mid = (l + r) // 2
                if num <= tails[mid]:
                    r = mid
                else:
                    l = mid + 1
            if l == len(tails):
                tails.append(num)
            else:
                tails[l] = num


        print(tails)    
        return (len(tails))

