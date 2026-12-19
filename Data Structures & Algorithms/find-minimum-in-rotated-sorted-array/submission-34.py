class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums) - 1 
        out = nums[l] 
        while l <= r: 
            if nums[l] < nums[r]: 
                out = min(out,nums[l]) 
                return out 
            
            m = (l+r) // 2 
            out = min(out,nums[m]) 

            if nums[l] <= nums[m]: 
                l = m + 1 
            else: 
                r = m - 1 

        return out 
            # 2 1 
            # 0 1 
            # l r 
            # m 
