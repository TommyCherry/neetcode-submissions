from collections import deque

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ans = 0
        
        queue = deque([(-1, -1)])

        for i in range(len(heights)):
            while queue and queue[-1][1] >= heights[i]:
                height = queue.pop()[1]
                ans = max(ans, height * (i - queue[-1][0] - 1))
            
            queue.append((i, heights[i]))
        
        # 1 2 2 4
        print(queue)
        r = len(heights)
        while len(queue) > 1:
            height = queue.pop()[1]
            ans = max(ans, height * (r - queue[-1][0] - 1))

        return ans