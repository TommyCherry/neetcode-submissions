class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxArea = min(heights[r], heights[l]) * (r - l)

        while l < r:
            l_height = heights[l]
            r_height = heights[r]
            
            height = min(l_height, r_height)
            
            if l_height == height:
                while l < r and heights[l] <= l_height:
                    l += 1
            else:
                while l < r and heights[r] <= r_height:
                    r -= 1
            area = min(heights[r], heights[l]) * (r - l)
            maxArea = max(area, maxArea)
            
        return maxArea