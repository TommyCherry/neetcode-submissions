"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(x.start for x in intervals)
        ends = sorted(x.end for x in intervals)

        i, j = 0, 0
        curr = best = 0

        while i < len(intervals):
            if starts[i] < ends[j]:
                # TODO: Process a starting event
                curr += 1
                i += 1
                best = max(best, curr)
            else:
                # TODO: Process an ending event
                curr -= 1
                j += 1


        return best