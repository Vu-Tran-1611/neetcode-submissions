class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0 
        stack = [] # pair: index,height 

        for i in range(len(heights)): 
            start = i
            while stack and stack[-1][1] > heights[i]: 
                currIdx,currHei = stack.pop() 
                res = max(res,currHei * (i - currIdx))
                start = currIdx 

            stack.append((start,heights[i])) 
        
        while stack: 
            idx,height = stack.pop() 
            res = max(res,height * (len(heights) - idx)) 
        
        return res 

            
