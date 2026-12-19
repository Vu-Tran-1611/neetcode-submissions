class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        out = [ ]
        for i in range(len(intervals)-1): 
            start = intervals[i][0] 
            end = intervals[i][1] 
            next_start = intervals[i+1][0] 
            next_end = intervals[i+1][1] 
            if end < next_start: 
                out.append([start,end]) 
            else: 
                nextInterval = [min(start,next_start),max(end,next_end)]
                intervals[i+1] = nextInterval 
        out.append(intervals[-1])
         
        return out 