class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums) - 1  
        out = nums[l]
        while l <= r: 
            if nums[l] < nums[r]: return out 
            m = (l + r ) // 2
            out = min(nums[m],out) 

            if nums[l] > nums[r]: 
                l = m + 1 
            else: 
                r = m - 1 
        
        return out 

        # 3 4 5 6 1 2 
        # 0 1 2 3 4 5 
        # l   m l   r 
