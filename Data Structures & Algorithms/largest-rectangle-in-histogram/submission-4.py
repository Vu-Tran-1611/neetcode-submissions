class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area = 0 
        stack = []
        for i,v in enumerate(heights): 
            start = i
            while stack and stack[-1][0] > v: 
                stackV,stackI = stack.pop() 
                area = max(area,stackV * (i-stackI)) 
                start = stackI 
            stack.append((v,start))

        while stack: 
            stackV,stackI = stack.pop() 
            area = max(area,stackV * (len(heights)-stackI))

        return area 