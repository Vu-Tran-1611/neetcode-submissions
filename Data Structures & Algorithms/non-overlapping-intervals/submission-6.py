class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x:x[0]) 
        prevEnd = intervals[0][1] 
        cnt = 0 

        for i in range(1,len(intervals)): 
            start = intervals[i][0]  
            end = intervals[i][1] 
            if start >= prevEnd: 
                prevEnd = end 
            else: 
                prevEnd = min(end,prevEnd) 
                cnt += 1 
            
        return cnt 