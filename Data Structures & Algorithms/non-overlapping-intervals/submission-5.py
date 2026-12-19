class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x:x[0]) 
        prevEnd = intervals[0][1] 
        cnt = 0
        for i in range(1,len(intervals)): 
            st = intervals[i][0]
            end = intervals[i][1] 
            if prevEnd > st: 
                cnt += 1 
                prevEnd = min(prevEnd,end)
            else: 
                prevEnd = end 
        
        return cnt 

