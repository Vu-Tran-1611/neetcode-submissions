class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] 
        res = 0
        for i,v in enumerate(heights):  
            start = i 
            while stack and stack[-1][1] > v: 
                stackIdx,stackV = stack.pop() 
                res = max(res,(i-stackIdx) * stackV)
                start = stackIdx 
            stack.append((start,v))

        while stack: 
            stackIdx,stackV = stack.pop() 
            res = max(res,stackV * (len(heights)-stackIdx) )

        return res 