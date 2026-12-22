class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        max_area = 0

        while l < r:
            height = min(heights[l], heights[r])
            area = height * (r - l)
            max_area = max(max_area, area)
            
            while l < r and heights[l] <= height:
                l += 1
            while l < r and heights[r] <= height:
                r -= 1
            
        return max_area