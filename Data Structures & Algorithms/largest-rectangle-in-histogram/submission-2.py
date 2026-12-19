class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # pair: height,index 
        res = 0 
        
        for i in range(len(heights)): 
            start = i 

            while stack and stack[-1][0] > heights[i]: 
                currH,currI  = stack.pop() 
                res = max(res, currH * (i - currI))
                start = currI 
            
            stack.append((heights[i],start)) 
        
        while stack: 
            currH,currI  = stack.pop()  
            res = max(res, currH * (len(heights) - currI) ) 
        
        return res 