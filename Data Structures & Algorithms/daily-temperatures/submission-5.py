class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] 
        out = [0] * len(temperatures)
        for i,v in enumerate(temperatures): 
            while stack and v > stack[-1][0]: 
                stackTemp, stackIdx  = stack.pop() 
                out[stackIdx] = i - stackIdx 
            stack.append((v,i)) 
        
        return out 