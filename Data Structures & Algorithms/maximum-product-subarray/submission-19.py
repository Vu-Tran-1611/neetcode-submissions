class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProd = 1 
        minProd = 1 
        res = nums[0]

        for n in nums: 
            tmp = maxProd * n   
            maxProd = max(tmp,minProd * n,n) 
            minProd = min(tmp,minProd * n,n) 
            res = max(res,maxProd)

        return res 