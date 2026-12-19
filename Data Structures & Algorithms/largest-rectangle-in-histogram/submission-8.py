class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (height,idx) 
        area = 0
        for i,v in enumerate(heights): 
            currentIdx = i 
            while stack and heights[i] < stack[-1][0]: 
                height,idx = stack.pop() 
                area = max(area,height * (i - idx)) 
                currentIdx = idx 
            
            stack.append((v,currentIdx)) 
        
        while stack: 
            height,idx = stack.pop() 
            area = max(area,  height * (len(heights) - idx) ) 

        return area 