class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]: 
        intervals.sort(key = lambda x:x[0]) 

        res = []

        for i in range(len(intervals)-1): 
            if intervals[i][1] < intervals[i+1][0]: 
                res.append(intervals[i]) 
            else: 
                newInterval = [min(intervals[i][0],intervals[i+1][0]), max(intervals[i][1],intervals[i+1][1]) ] 
                intervals[i+1] = newInterval  
        
        res.append(intervals[-1])
 
        return res 

