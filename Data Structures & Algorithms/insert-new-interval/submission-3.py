class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals: return []
        output = [] 

        for i in range(len(intervals)): 
            start,end = intervals[i] 
            if end < newInterval[0]: 
                output.append([start,end]) 
            elif newInterval[1] < start:    
                output.append(newInterval)
                return output + intervals[i:] 
            else: 
                newInterval = [min(newInterval[0],start),max(newInterval[1],end)] 
        
        output.append(newInterval) 
        return output
