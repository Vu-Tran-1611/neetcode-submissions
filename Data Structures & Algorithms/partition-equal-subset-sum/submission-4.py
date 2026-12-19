class Solution:
    def canPartition(self, nums: List[int]) -> bool: 
       
        if sum(nums) % 2 != 0: 
            return False 
        
        #dp[i] = sum of n in nums to all the previous one in dp 
        dp = set() 
        dp.add(0)
        half = sum(nums) // 2
        for n in nums: 
            copy_dp = dp.copy()
            for i in dp: 
                newSum = n + i 
                if newSum == half: return True 
                if newSum < half: copy_dp.add(newSum) 
            
            dp = copy_dp 
        
        return False