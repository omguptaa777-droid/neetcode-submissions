class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        n = len(intervals)
        prevEnd = intervals[0][1]
        ans = 0
        for i in range(1,n):
            if intervals[i][0] < prevEnd:
                prevEnd = min(prevEnd,intervals[i][1])
                ans += 1
            else:
                prevEnd = intervals[i][1]

        return ans                