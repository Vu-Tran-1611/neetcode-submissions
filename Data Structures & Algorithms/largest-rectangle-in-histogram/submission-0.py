class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = [] # pair: (index,height)   
        for i,h in enumerate(heights): 
            start = i
            while stack and h < stack[-1][1]: 
                idx,height = stack.pop() 
                res = max(res,height * (i-idx)) 
                start = idx
            
            stack.append((start,h)) 
        
        while stack: 
            idx,height = stack.pop()
            res = max(res, height * (len(heights)-idx))

        return res