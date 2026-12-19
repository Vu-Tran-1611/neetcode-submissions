class Solution:
    def findMin(self, nums: List[int]) -> int: 
        l = 0 
        r = len(nums) - 1  
        out = nums[l]
        while l <= r:  
            if nums[l] < nums[r] : 
                out = min(nums[l],out)
                return out 
            m = (l + r ) // 2
            out = min(nums[m],out) 
            if nums[m] >= nums[l]: 
                l = m + 1 
            else: 
                r = m - 1 
        return out 

        # 3 4 5 1 2 
        # 0 1 2 3 4 
        # l   m l r   
