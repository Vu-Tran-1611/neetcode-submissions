class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0 : 
            return False 
        
        target = sum(nums) // 2 
        dp = set() 
        dp.add(0) 

        for n in nums: 
            copy_dp = dp.copy() 
            
            for m in dp: 
                new_sum = n + m 
                if new_sum == target: 
                    return True 
                if new_sum < target: 
                    copy_dp.add(new_sum) 
            
            dp = copy_dp 
        
        return False 