class Solution:
    def trap(self, height: List[int]) -> int:
        L = 0 
        R = len(height)-1  
        maxLeftHeight = height[L]
        maxRightHeight = height[R]
        out = 0  
        while L < R: 
            if maxLeftHeight < maxRightHeight:   
                L += 1  
                maxLeftHeight = max(maxLeftHeight,height[L]) 
                out += maxLeftHeight - height[L]  
            else: 
                R -= 1 
                maxRightHeight = max(maxRightHeight,height[R])
                out += maxRightHeight - height[R]  
        
        return out 
