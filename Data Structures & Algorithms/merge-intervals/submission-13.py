class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0]) 
        out = []
        for i in range(len(intervals)-1): 
            start = intervals[i][0] 
            end = intervals[i][1] 

            nextStart = intervals[i+1][0] 
            nextEnd = intervals[i+1][1] 

            if end >= nextStart: 
                intervals[i+1] = [start,max(end,nextEnd)] 
            else: 
                out.append([start,end]) 
        
        out.append(intervals[-1]) 
        return out 