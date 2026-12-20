class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        bestMax,curMax,currMin = nums[0],1,1

        for n in nums: 
            tmp = n * curMax 
            currMax = max(tmp,currMin * n,n) 
            currMin = min(tmp,currMin * n,n) 
            if currMax > bestMax: 
                bestMax = currMax  
                
        return bestMax