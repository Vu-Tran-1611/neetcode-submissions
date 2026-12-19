class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0: 
            return False 
        
        half = sum(nums) // 2 

        dp = set() 
        dp.add(0)

        for n in nums: 
            copy = dp.copy() 
            for i in dp: 
                newSum = n + i 
                if newSum == half: return True 
                if newSum < half: copy.add(newSum) 
            
            dp = copy
        
        return False 

