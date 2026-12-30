class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [-1]
        ans = 0
        
        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0

            while len(stack) > 1 and heights[stack[-1]] >= h:
                height = heights[stack.pop()]
                l = stack[-1]
                width = i - l - 1

                ans = max(ans, width * height)
            
            stack.append(i)
    
        return ans