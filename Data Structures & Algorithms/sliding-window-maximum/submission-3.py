from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque()
        ans = []

        for i, num in enumerate(nums):
            while queue and queue[-1][1] <= num:
                queue.pop()
            
            queue.append([i, num])
            
            if queue[0][0] <= i - k:
                queue.popleft()
            
            if i >= k - 1:
                ans.append(queue[0][1])
        
        return ans