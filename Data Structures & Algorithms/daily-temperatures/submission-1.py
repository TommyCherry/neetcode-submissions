class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)

        for r, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                l = stack.pop()
                ans[l] = r - l
            stack.append(r)
        return ans