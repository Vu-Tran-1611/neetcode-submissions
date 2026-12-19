class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0] * len(temperatures) 
        stack = [ ] 

        for i,v in enumerate(temperatures): 
            while stack and v > stack[-1][0]: 
                t = stack.pop()
                results[t[1]] = i - t[1]
            stack.append((v,i)) 
        
        return results 
    

