class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        bestMax,currMax,currMin = nums[0],1,1

        for n in nums: 
            tmp = n * currMax 
            currMax = max(tmp,currMin * n,n) 
            currMin = min(tmp,currMin * n,n) 
            if currMax > bestMax: 
                bestMax = currMax  
                
        return bestMax