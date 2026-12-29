"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        n = len(intervals)
        end = []
        for i in range(n):
            if end and intervals[i].start >= end[0]:
                heapq.heappop(end)
            heapq.heappush(end,intervals[i].end)
        
        return len(end)

        