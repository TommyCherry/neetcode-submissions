class Solution:
    def quicksort(self, nums):
        def partition(l, r):
            pivot = nums[r]
            i = l
            
            for j in range(l, r):
                if nums[j] < pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1

            nums[i], nums[r] = nums[r], nums[i]
            return i
        def sort(l, r):
            if l >= r:
                return
            
            p = partition(l, r)
            sort(l, p - 1)
            sort(p + 1, r)
        sort(0, len(nums) - 1)

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        arr = [(x ** 2 + y ** 2, x, y) for x, y in points]
        self.quicksort(arr)
        
        return [[arr[i][1], arr[i][2]] for i in range(k)]
        