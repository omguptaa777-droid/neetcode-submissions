class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        res = []
        newStart = newInterval[0]
        newEnd = newInterval[1]

        for i in range(n):
            start,end = intervals[i][0],intervals[i][1]
            if end < newStart:
                res.append([start,end])
            elif start > newEnd:
                res.append([newStart,newEnd]) 
                return res + intervals[i:]
            else:
                newStart = min(start,newStart)
                newEnd = max(end,newEnd)
        res.append([newStart,newEnd])
        return res
                