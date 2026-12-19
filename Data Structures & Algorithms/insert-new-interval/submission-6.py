class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        out = [] 

        for i in range(len(intervals)):   
            start,end = intervals[i]
            if newInterval[1] < start:  
                out.append(newInterval) 
                out += intervals[i:] 
                return out
            if end < newInterval[0]: 
                out.append([start,end])  
            else: 
                newInterval = [min(start,newInterval[0]),max(end,newInterval[1])] 

        out.append(newInterval) 
        return out 



        