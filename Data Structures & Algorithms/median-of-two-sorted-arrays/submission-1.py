class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m, n = len(nums1), len(nums2)

        half = (m + n) // 2

        if m > n: # shorter one first
            nums1, nums2 = nums2, nums1
            m, n = n, m
        
        l, r = 0, m

        while l <= r:
            i = (l + r) // 2
            j = half - i

            A_left = nums1[i - 1] if i > 0 else float("-inf")
            A_right = nums1[i] if i < m else float("inf")
            B_left = nums2[j - 1] if j > 0 else float("-inf")
            B_right = nums2[j] if j < n else float("inf")

            if A_left > B_right:
                r = i - 1
            elif A_right < B_left:
                l = i + 1
            else:
                if (m + n) % 2:
                    return min(A_right, B_right)
                else:
                    return (max(A_left, B_left) + min(A_right, B_right)) / 2