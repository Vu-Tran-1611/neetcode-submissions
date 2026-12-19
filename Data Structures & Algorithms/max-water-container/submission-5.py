class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVolume = 0 
        l = 0 
        r = len(heights) - 1 
        while l < r: 
            if heights[l] < heights[r]: 
                maxVolume = max( (r-l) * heights[l],maxVolume )
                l += 1 
            else: 
                maxVolume = max( (r-l) * heights[r],maxVolume )
                r -= 1 
        
        return maxVolume 

