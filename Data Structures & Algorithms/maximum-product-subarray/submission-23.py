class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0] 
        currMax = currMin = 1 

        for n in nums: 
            tmp = currMax * n 
            currMax = max(tmp,currMin * n,n) 
            currMin = min(tmp,currMin * n,n)
            res = max(res,tmp) 
        
        return res 