class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        curr = intervals[0]
        ans = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] < curr[1]:
                ans += 1
                if intervals[i][1] < curr[1]:
                    curr = intervals[i]
            else:
                curr = intervals[i]
        return ans
