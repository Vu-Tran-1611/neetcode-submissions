class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]: 
        if len(intervals) == 1: 
            return intervals  

        intervals.sort(key = lambda x:x[0]) 

        prev = intervals[0]
        res = []

        for i in range(1,len(intervals)): 
            if prev[1] >= intervals[i][0]: 
                res.append([
                    min(prev[0],intervals[i][0]), 
                    max(prev[1],intervals[i][1])
                ])
            else:  
                res.append(intervals[i])
                prev = intervals[i]
        
        return res 

