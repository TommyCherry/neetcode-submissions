class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        half = (len(nums1) + len(nums2) + 1) // 2

        # shorter array first
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        m, n = len(nums1), len(nums2)
        
        # 2 4 6
        # 1 2 3 4
        l, r = 0, m

        while l <= r:
            mid = (l + r) // 2
            
            i = mid
            j = half - i

            a_left = nums1[i - 1] if i > 0 else float("-inf")
            a_right = nums1[i] if i < m else float("inf")
            b_left = nums2[j - 1] if j > 0 else float("-inf")
            b_right = nums2[j] if j < n else float("inf")

            if a_left > b_right:
                r = mid - 1
            elif b_left > a_right:
                l = mid + 1
            else:
                if (m + n) % 2:
                    return max(a_left, b_left)
                else:
                    return (max(a_left, b_left) + min(a_right, b_right)) / 2