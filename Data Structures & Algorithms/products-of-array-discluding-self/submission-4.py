class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1] * len(nums) 
        suff = [1] * len(nums) 

        for i in range(1,len(nums)): 
            pref[i] *= nums[i-1] * pref[i-1] 
        
        for i in range(len(nums)-2,-1,-1): 
            suff[i] *= nums[i+1] * suff[i+1] 
        
        out = []
        for i in range(len(nums)):
            out.append(pref[i] * suff[i]) 
        
        return out 