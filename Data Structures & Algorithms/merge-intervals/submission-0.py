class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)

        if n == 1: return intervals

        intervals.sort()
        
        res = [intervals[0]]
        
        j = 1
        while j < n:
            if intervals[j][0] <= res[-1][1] :
                res[-1][1] = max(res[-1][1],intervals[j][1])
            else:
                res.append(intervals[j])
            j += 1

        return res
            