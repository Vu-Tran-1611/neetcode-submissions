class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0 
        l = 0 
        r = len(height) - 1 
        maxLeftHeight = height[l] 
        maxRightHeight = height[r] 

        while l < r: 
            if maxLeftHeight < maxRightHeight: 
                l += 1 
                maxLeftHeight = max(height[l],maxLeftHeight) 
                res += maxLeftHeight - height[l]
            else: 
                r -= 1
                maxRightHeight = max(height[r],maxRightHeight) 
                res += maxRightHeight - height[r]  

        return res