class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0 
        r = len(height) - 1 
        maxLH = height[l] 
        maxRH = height[r] 

        cnt = 0 

        while l < r: 
            if maxLH < maxRH: 
                l += 1
                maxLH = max(height[l],maxLH) 
                cnt += maxLH - height[l] 
            else: 
                r -= 1 
                maxRH = max(height[r],maxRH) 
                cnt += maxRH - height[r]

        return cnt 