class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        currMaxProd = 1  
        currMinProd = 1 
        maxProd = nums[0]
        for n in nums: 
            currMaxProd = max(currMaxProd * n,currMinProd * n,n) 
            currMinProd = min(currMaxProd * n,currMinProd * n,n)
            maxProd = max(maxProd,currMaxProd) 
        return maxProd 




