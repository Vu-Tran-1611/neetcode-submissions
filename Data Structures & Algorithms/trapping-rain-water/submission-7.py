class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0 
        r = len(height) - 1 

        maxLeft = height[l] 
        maxRight = height[r]
        total = 0 

        while l < r: 
            if height[l] < height[r]: 
                l += 1 
                maxLeft = max(maxLeft,height[l])    
                total += maxLeft - height[l] 
            
            else: 
                r -= 1 
                maxRight = max(maxRight,height[r]) 
                total += maxRight - height[r] 
        
        return total 