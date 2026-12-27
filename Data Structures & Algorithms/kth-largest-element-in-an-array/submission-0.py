import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        target = len(nums) - k

        def partition(l, r):
            p = random.randint(l, r)
            nums[p], nums[r] = nums[r], nums[p]
            
            pivot = nums[r]
            
            i = l
            # TODO: Partition the array around the pivot.
            for j in range(l, r):
                if nums[j] < pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                
            # Return the pivot's final index.
            nums[i], nums[r] = nums[r], nums[i]
            return i

        l, r = 0, len(nums) - 1

        while l < r:
            p = partition(l, r)
            
            if p < target:
                l = p + 1
            elif p > target:
                r = p - 1
            else:
                break
        return nums[target]
            