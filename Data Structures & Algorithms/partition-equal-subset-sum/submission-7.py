class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0: 
            return False 
        
        target = sum(nums) // 2 

        dp = {0}

        for n in nums: 
            copy_dp = dp.copy()
            for m in dp:  
                newSum = n + m 
                if newSum == target: return True 
                elif newSum < target: copy_dp.add(newSum) 
            
            dp = copy_dp  
        
        return False 