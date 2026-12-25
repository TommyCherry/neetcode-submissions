class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = [nums[0]]

        for num in nums:
            if num > tails[-1]:
                tails.append(num)
            else:
                l, r = 0, len(tails) - 1

                while l < r:
                    mid = (l + r) // 2
                    if num == tails[mid]:
                        l = mid
                        break
                    if num < tails[mid]:
                        r = mid
                    else:
                        l = mid + 1
                tails[l] = num


        print(tails)    
        return (len(tails))

