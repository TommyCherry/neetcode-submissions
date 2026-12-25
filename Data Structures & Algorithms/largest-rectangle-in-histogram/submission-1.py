class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        left = [-1] * len(heights)

        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] >= h:
                stack.pop()
            
            left[i] = stack[-1] if stack else -1
            
            stack.append(i)


        stack = []
        right = [len(heights)] * len(heights)

        for i in reversed(range(len(heights))):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            
            right[i] = stack[-1] if stack else len(heights)
            
            stack.append(i)
        
        ans = 0

        for i in range(len(heights)):
            ans = max(ans, heights[i] * (right[i] - left[i] - 1))
        return ans