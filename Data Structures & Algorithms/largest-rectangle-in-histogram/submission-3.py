class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area = 0 
        stack = [] # pair: (v,idx) 
        for i,v in enumerate(heights):  
            start = i 
            while stack and v < stack[-1][0]:  
                stackV,stackIdx = stack.pop() 
                area = max(area,stackV * (i - stackIdx)) 
                start = stackIdx 

            stack.append((v,start))  
        
        while stack: 
            v,i = stack.pop() 
            area = max(area,v * (len(heights)-i))        
        return area 