import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def partition(l, r):
            pivot = nums[random.randint(l, r)]
            lt, i, gt = l, l, r

            while i <= gt:
                if nums[i] < pivot:
                    nums[i], nums[lt] = nums[lt], nums[i]
                    i += 1
                    lt += 1
                elif nums[i] > pivot:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1
            return lt, gt
        
        l, r = 0, len(nums) - 1

        target = len(nums) - k

        while l < r:
            lt, gt = partition(l, r)

            if lt > target:
                r = lt - 1
            elif gt < target:
                l = gt + 1
            else:
                break
        return nums[target]