class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = float("-inf")
        maxProd = 1
        minProd = 1 
        for n in nums:  
            newProd = n * maxProd
            maxProd = max(newProd,minProd*n,0) 
            minProd = min(newProd,minProd*n,0) 
            res = max(res,maxProd) 
        
        return res 
