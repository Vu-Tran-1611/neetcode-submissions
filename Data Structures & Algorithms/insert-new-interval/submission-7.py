class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        out = []
        for i in range(len(intervals)):  
            start = intervals[i][0] 
            end = intervals[i][1] 

            if newInterval[1] < start: 
                out.append(newInterval) 
                return out + intervals[i:] 
            
            if end < newInterval[0]: 
                out.append([start,end]) 
            
            else: 
                newInterval = [min(start,newInterval[0]),max(end,newInterval[1])] 
        
        out.append(newInterval) 
        return out 
    