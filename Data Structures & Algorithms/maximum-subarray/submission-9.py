class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0] 
        maxSum = 0 

        for n in nums: 
            maxSum = n + max(maxSum,0)
            res = max(maxSum,res) 
        
        return res 

        # 2 -3 4 -2 2 1 
        # r   
        # m     

        # res = 5 