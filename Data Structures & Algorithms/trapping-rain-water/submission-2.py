class Solution:
    def trap(self, height: List[int]) -> int:
        N = len(height)
        prefix = [0 for _ in range(N)]
        prefix[0] = height[0]

        suffix = [0 for _ in range(N)]
        suffix[-1] = height[-1]
        
        for i in range(1, N):
            prefix[i] = max(prefix[i - 1], height[i])
            suffix[N - i - 1] = max(suffix[N - i], height[N - i - 1])
        
        total = 0
        for i in range(1, N - 1):
            total += min(prefix[i], suffix[i]) - height[i]
        return total