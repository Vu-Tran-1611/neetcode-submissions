class Solution:
    def maxArea(self, heights: List[int]) -> int:
        out = 0 
        l = 0 
        r = len(heights) - 1 
        while l < r :  
            water = 0 
            if heights[l] < heights[r]:   
                water = heights[l] * (r-l)
                l += 1   
            else: 
                water = heights[r] * (r-l)
                r -= 1  
            out = max(out,water)
        return out 
            
