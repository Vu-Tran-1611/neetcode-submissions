class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        total = 0 
        stack = [] # i,v 

        for i,v in enumerate(heights): 
            start = i 
            while stack and stack[-1][1] > v: 
                idx,val = stack.pop()   
                total = max(total, (i - idx) * val) 
                start = idx  

            stack.append((start,v)) 
        
        while stack: 
            idx,val = stack.pop() 
            total = max(total, (len(heights) - idx) * val)
        
        return total 
