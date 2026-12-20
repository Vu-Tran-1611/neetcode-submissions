class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (v,i)

        bestArea = 0 
        for i,v in enumerate(heights): 
            start = i 
            
            while stack and stack[-1][0] > v: 
                stackV,stackI = stack.pop() 
                bestArea = max(bestArea, (i-stackI) * stackV) 
                start = stackI 
            
            stack.append((v,start)) 
        
        while stack: 
            stackV,stackI = stack.pop() 
            bestArea = max(bestArea, (len(heights) - stackI) * stackV )

        return bestArea 