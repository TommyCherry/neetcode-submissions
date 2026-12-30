class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [[-1, -1]]
        ans = 0
        
        for i in range(len(heights)):

            while stack and stack[-1][1] >= heights[i]:
                height = stack.pop()[1]
                l = stack[-1][0]
                width = i - l - 1
                ans = max(ans, width * height)
            
            stack.append([i, heights[i]])
        
        r = len(heights)
        while len(stack) > 1:
            height = stack.pop()[1]
            l = stack[-1][0]
            width = r - l - 1
            ans = max(ans, width * height)

        return ans