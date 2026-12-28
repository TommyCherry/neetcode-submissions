class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        ans = 0
        N = len(nums)
        min_right = [nums[0]] # lowest possible last element for a subsequence of length n

        for i in range(1, N):
            
            j = len(min_right)

            while j > 0 and nums[i] <= min_right[j - 1]:
                j -= 1

            print(i, j)
            if j == len(min_right):
                min_right.append(nums[i])
            else:
                min_right[j] = nums[i]
            
            
            print(min_right)
        # 9
        # 1
        # 1 4
        # 1 2
        # 1 2 3
        # 1 2 3
        # 1 2 3 7

        # 1 3 5 7 9 13.  4

        # 0
        # 0 3
        # 0 1
        # 0 1 3
        # 0 1 2
        # 0 1 2 3

        return len(min_right)