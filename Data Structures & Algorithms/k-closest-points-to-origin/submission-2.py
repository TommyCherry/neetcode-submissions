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
        arr = [(p[0] ** 2 + p[1] ** 2, p[0], p[1]) for p in points]
        self.quicksort(arr)
        ans = []
        for i in range(k):
            ans.append([arr[i][1], arr[i][2]])
        return ans
        