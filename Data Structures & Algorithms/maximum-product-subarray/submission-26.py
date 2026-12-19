class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = float("-inf") 
        currMax = currMin = 1 
        
        for n in nums: 
            tmp = currMax * n 
            currMax = max(tmp,currMin*n,n) 
            currMin = min(tmp,currMin*n,n) 
            res = max(currMax,res) 
        
        return res 