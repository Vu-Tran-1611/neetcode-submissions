class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]: 
        intervals.sort(key = lambda x:x[0])
        out = []
        for i in range(len(intervals)-1): 
            s1,e1 = intervals[i] 
            s2,e2 = intervals[i+1] 
            if e1 >= s2: 
                intervals[i+1] = [min(s1,s2),max(e2,e1)]   
            else: 
                out.append(intervals[i])
        
        out.append(intervals[-1]) 

        return out 
