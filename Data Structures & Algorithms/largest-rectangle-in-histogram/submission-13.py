class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [[-1, -1]]
        ans = 0
        
        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0

            while stack and stack[-1][1] >= h:
                height = stack.pop()[1]
                l = stack[-1][0]
                width = i - l - 1

                ans = max(ans, width * height)
            
            stack.append([i, h])
    
        return ans