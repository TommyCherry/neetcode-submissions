import random

class Solution:
    def quickselect(self, nums, k):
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

            # TODO: Decide which partition to explore,
            if p < k - 1:
                l = p + 1
            elif p > k - 1:
                r = p - 1
            else:
                break
        return nums[:k]


    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        arr = [(x**2 + y**2, x, y) for x, y in points]

        return [[x, y] for _, x, y in self.quickselect(arr, k)]

        